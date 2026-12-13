"""Read-only data access and the S1 case file (build_approach §3, Schema.md §5).

Every database is ATTACHed read-only (file:...?mode=ro) to one in-memory connection, and every
query is parameterized by IDs and the case's as_of. Rules applied here:
  * cutoff: a row is visible only if reported_on <= as_of (§5.1)
  * snapshots: the latest visible row per (delivery, event) or (delivery, metric) (§5.1)
  * primary metric from stage='outcome' rows only; secondary filtered by metric name (§5.2)
  * pooling adds counts, never rates (§5.2)
  * ad-limit in force: strict rule, effective_on <= as_of and reported_on <= as_of (§5.3, D7)
  * bookable = case scope with eligible = 1; $0 cap = closed; no cap and no ad-limit = bounded by the
    brief budget (§5.4, D10)
  * A/B arms pool eligible deliveries only, with an imbalance flag (§5.5, D9)
"""
from __future__ import annotations

import csv
import os
import re
import sqlite3
import struct
from collections import defaultdict
import threading
from pathlib import Path
from urllib.parse import quote

from schema import (
    AdInfo, AdLimitInForce, ArmSummary, Brief, CaseContext, CaseFile, Candidate, Comparison, MediaFile,
    MetricValue, OtherDelivery, OutcomeSnapshot, PeerDelivery, Request, ScopeInfo, SecondarySnapshot,
    VideoAvailability,
)

ROOT = Path(__file__).resolve().parents[1]
DATASET = Path(os.environ.get("ORCH_DATASET") or ROOT / "dataset")   # ORCH_DATASET overrides the location

DBS = {  # alias -> table/file name
    "cs": "case_scopes", "dr": "delivery_report", "ad": "ads", "al": "ad_limits",
    "orp": "outcome_reports", "sr": "secondary_reports", "ab": "ab_tests", "vs": "video_segment_metrics",
}
REQUEST_FILES = {"scored": "marketing_requests.csv", "sample": "sample_marketing_requests.csv"}
BRIEF_ID_RE = re.compile(r"Campaign ID\*\*\s*`(campaign_\d+)`")
TOTAL_RE = re.compile(r"\*\*Total budget\*\*\s*USD\s*([\d,\.]+?)\.?(?:\s|$)")
TESTING_RE = re.compile(r"\*\*Testing allowance\*\*[^\n]*?USD\s*([\d,\.]+?)\.?(?:\s|$)")
CONTRIBUTION_RE = re.compile(r"contribution is \$\s*([\d,]+(?:\.\d+)?)", re.I)

# Keyword flags on ad_limits.reason (Schema §5.4, open item 4: tolerant, raw text always returned).
REASON_FLAGS = [
    ("finance_terms", r"contribution is \$"),
    ("not_for_current_booking", r"not approved for the current|too late to use|not the accepted"),
    ("next_cycle", r"\bnext\b|\blater\b|\bafter (?:the|this) (?:next|revision|review)|resumes|returns at"),
    ("provisional", r"provisional|preliminary|unsigned|draft|initial|earlier|superseded"),
    ("indivisible", r"indivisible|no partial placement"),
    ("creative_requirement", r"\bmust\b|\brequire|\bexcluded\b|\boutside (?:the|this)\b|not in this booking|"
                             r"cannot use this booking|\bonly\b|\bkeep\b"),
    ("test_quote", r"per arm|each arm|readout|experiment|test slot|assigned users"),
    ("market_conflict", r"other market|another store|names the"),
]


def reason_flags(reason: str, max_spend: float | None, remaining_capacity: int | None) -> list[str]:
    flags = [name for name, pat in REASON_FLAGS if re.search(pat, reason or "", re.I)]
    if max_spend == 0:
        flags.insert(0, "hard_stop")
    if remaining_capacity is not None:
        flags.append("unit_capacity")
    return flags


def _f(v: str | None) -> float | None:
    v = (v or "").strip()
    return float(v) if v else None


def r2(x: float | None) -> float | None:
    """2-decimal round half to even, applied once to the pooled value (E2: matches 476/476 reference values;
    e.g. 3.625 -> 3.62). The gate compares plan values to these exactly (P6 tolerance 0.0)."""
    return None if x is None else round(x + 0.0, 2)


def passes(value: float, op: str, limit: float) -> bool:
    """A value exactly at the limit passes (§5.2)."""
    return value <= limit + 1e-9 if op == "<=" else value >= limit - 1e-9


# ------------------------------------------------------------------------------------------------
# Media headers (ported from schema_map/scripts/13_media_check.py): header bytes only, never content.
# ------------------------------------------------------------------------------------------------

def _jpeg_dims(p: Path):
    with open(p, "rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            b = f.read(1)
            while b and b != b"\xff":
                b = f.read(1)
            while b == b"\xff":
                b = f.read(1)
            if not b:
                return None
            marker = b[0]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            seglen = struct.unpack(">H", f.read(2))[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                f.read(1)
                h, w = struct.unpack(">HH", f.read(4))
                return w, h
            f.seek(seglen - 2, 1)


def _mp4_info(p: Path) -> dict:
    data = p.read_bytes()
    out: dict = {}

    def walk(buf, start, end):
        i = start
        while i + 8 <= end:
            size, typ = struct.unpack(">I4s", buf[i:i + 8])
            hdr = 8
            if size == 1:
                size = struct.unpack(">Q", buf[i + 8:i + 16])[0]
                hdr = 16
            elif size == 0:
                size = end - i
            if size < hdr:
                break
            typ = typ.decode("latin1")
            body = i + hdr
            if typ in ("moov", "trak", "mdia"):
                walk(buf, body, i + size)
            elif typ == "mvhd":
                if buf[body] == 1:
                    ts, dur = struct.unpack(">IQ", buf[body + 20:body + 32])
                else:
                    ts, dur = struct.unpack(">II", buf[body + 12:body + 20])
                out["duration_s"] = round(dur / ts, 3) if ts else None
            elif typ == "tkhd" and "width" not in out:
                w, h = struct.unpack(">II", buf[i + size - 8:i + size])
                if w and h:
                    out["width"], out["height"] = w >> 16, h >> 16
            i += size

    walk(data, 0, len(data))
    return out


def media_paths(cell: str | None) -> list[str]:
    """A media_path cell can hold several newline-separated paths (carousels)."""
    return [p.strip() for p in (cell or "").splitlines() if p.strip()]


def media_kind(paths: list[str]) -> str:
    if not paths:
        return "text"
    if any(p.lower().endswith(".mp4") for p in paths):
        return "video"
    return "carousel" if len(paths) > 1 else "image"


# ------------------------------------------------------------------------------------------------
# Connection
# ------------------------------------------------------------------------------------------------

class DB:
    def __init__(self, dataset: Path = DATASET):
        self.dataset = Path(dataset)
        # One connection per thread (E5 finding 1): a shared connection corrupted case files under concurrency.
        # check_same_thread stays on, so any cross-thread use raises at once instead of silently.
        self.con = sqlite3.connect("file::memory:", uri=True)
        self.con.row_factory = sqlite3.Row
        for alias, table in DBS.items():
            uri = "file:" + quote((self.dataset / f"{table}.sqlite").as_posix(), safe="/:") + "?mode=ro"
            self.con.execute("ATTACH DATABASE ? AS " + alias, (uri,))   # alias is a fixed constant
        self.requests = self._load_requests()
        self.briefs = self._load_briefs()
        self._media: dict[str, MediaFile] = {}

    def close(self) -> None:
        self.con.close()

    def q(self, sql: str, params: tuple | list = ()) -> list[dict]:
        return [dict(r) for r in self.con.execute(sql, tuple(params))]

    # -- CSV and markdown sources ------------------------------------------------------------
    def _load_requests(self) -> dict[str, Request]:
        out: dict[str, Request] = {}
        for set_name, fname in REQUEST_FILES.items():
            with open(self.dataset / fname, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    out[r["case_id"]] = Request(
                        case_id=r["case_id"], campaign_id=r["campaign_id"], question=r["question"],
                        as_of=r["as_of"], decision_deadline=r["decision_deadline"],
                        budget_usd=float(r["budget_usd"]), objective=r["objective"],
                        success_event=r["success_event"], outcome_value_usd=_f(r["outcome_value_usd"]),
                        incentive_cost_usd=_f(r["incentive_cost_usd"]), secondary_metric=r["secondary_metric"],
                        secondary_operator=r["secondary_operator"],
                        secondary_limit_pct=float(r["secondary_limit_pct"]), request_set=set_name)
        return out

    def _load_briefs(self) -> dict[str, Brief]:
        out: dict[str, Brief] = {}
        for p in sorted((self.dataset / "campaign_briefs").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            m = BRIEF_ID_RE.search(text)          # match by the ID written inside the brief
            if not m:
                continue
            tot, test = TOTAL_RE.search(text), TESTING_RE.search(text)
            out[m.group(1)] = Brief(
                campaign_id=m.group(1), file=p.name, text=text,
                total_budget_usd=float(tot.group(1).replace(",", "")) if tot else None,
                testing_allowance_usd=float(test.group(1).replace(",", "")) if test else None)
        return out

    def media_file(self, rel: str) -> MediaFile:
        if rel not in self._media:
            p = self.dataset / rel
            ext = p.suffix.lower().lstrip(".")
            m = MediaFile(path=rel, name=p.name, type=ext)
            if p.is_file():
                m.size_bytes = p.stat().st_size
                try:
                    if ext in ("jpg", "jpeg"):
                        wh = _jpeg_dims(p)
                        if wh:
                            m.width, m.height = wh
                    elif ext == "mp4":
                        info = _mp4_info(p)
                        m.width, m.height, m.duration_s = info.get("width"), info.get("height"), info.get("duration_s")
                except Exception:      # a header we can't parse leaves the fields empty
                    pass
            self._media[rel] = m
        return self._media[rel]

    def video_duration(self, media_cell: str | None) -> tuple[str | None, float | None]:
        vids = [p for p in media_paths(media_cell) if p.lower().endswith(".mp4")]
        if not vids:
            return None, None
        return vids[0], self.media_file(vids[0]).duration_s

    # -- Queries (all parameterized) ---------------------------------------------------------
    def scopes(self, case_id: str) -> list[dict]:
        return self.q("SELECT * FROM cs.case_scopes WHERE case_id = ? ORDER BY scope_id", (case_id,))

    def case_deliveries(self, case_id: str) -> list[dict]:
        return self.q("""
            SELECT d.*, s.eligible, s.max_spend_usd AS scope_cap
            FROM cs.case_scopes s JOIN dr.delivery_report d ON d.scope_id = s.scope_id
            WHERE s.case_id = ? ORDER BY d.delivery_id""", (case_id,))

    def latest_outcomes(self, delivery_ids: list[str], as_of: str, event: str | None) -> dict[str, dict]:
        """Latest visible stage='outcome' snapshot per delivery (for one event, or per event if None)."""
        if not delivery_ids:
            return {}
        ph = ",".join("?" * len(delivery_ids))
        ev_sql, ev_par = ("AND o.event = ?", [event]) if event else ("", [])
        rows = self.q(f"""
            WITH v AS (
              SELECT o.*, ROW_NUMBER() OVER (PARTITION BY o.delivery_id, o.event
                                             ORDER BY o.reported_on DESC, o.report_id DESC) AS rn
              FROM orp.outcome_reports o
              WHERE o.delivery_id IN ({ph}) AND o.reported_on <= ? AND o.stage = 'outcome' {ev_sql})
            SELECT * FROM v WHERE rn = 1 ORDER BY delivery_id, event""", [*delivery_ids, as_of, *ev_par])
        if event:
            return {r["delivery_id"]: r for r in rows}
        out: dict[str, list] = defaultdict(list)
        for r in rows:
            out[r["delivery_id"]].append(r)
        return dict(out)

    def latest_secondary(self, delivery_ids: list[str], as_of: str, metric: str) -> dict[str, dict]:
        if not delivery_ids:
            return {}
        ph = ",".join("?" * len(delivery_ids))
        rows = self.q(f"""
            WITH v AS (
              SELECT r.*, ROW_NUMBER() OVER (PARTITION BY r.delivery_id, r.metric
                                             ORDER BY r.reported_on DESC, r.report_id DESC) AS rn
              FROM sr.secondary_reports r
              WHERE r.delivery_id IN ({ph}) AND r.reported_on <= ? AND r.metric = ?)
            SELECT * FROM v WHERE rn = 1""", [*delivery_ids, as_of, metric])
        return {r["delivery_id"]: r for r in rows}

    def visible_report_ids(self, delivery_ids: list[str], as_of: str) -> set[str]:
        if not delivery_ids:
            return set()
        ph = ",".join("?" * len(delivery_ids))
        rows = self.q(f"""
            SELECT report_id FROM orp.outcome_reports WHERE delivery_id IN ({ph}) AND reported_on <= ?
            UNION ALL
            SELECT report_id FROM sr.secondary_reports WHERE delivery_id IN ({ph}) AND reported_on <= ?""",
                      [*delivery_ids, as_of, *delivery_ids, as_of])
        return {r["report_id"] for r in rows}

    def outcome_history(self, delivery_id: str, as_of: str) -> list[dict]:
        return self.q("""SELECT * FROM orp.outcome_reports WHERE delivery_id = ? AND reported_on <= ?
                         ORDER BY event, reported_on, report_id""", (delivery_id, as_of))

    def ad_limit_versions(self, case_id: str) -> list[dict]:
        return self.q("""
            SELECT l.* FROM al.ad_limits l JOIN cs.case_scopes s ON s.scope_id = l.scope_id
            WHERE s.case_id = ? ORDER BY l.ad_id, l.scope_id, l.effective_on, l.reported_on""", (case_id,))

    def pair_limit_versions(self, ad_id: str, scope_id: str) -> list[dict]:
        return self.q("""SELECT * FROM al.ad_limits WHERE ad_id = ? AND scope_id = ?
                         ORDER BY effective_on, reported_on""", (ad_id, scope_id))

    def ads(self, ad_ids: list[str]) -> list[dict]:
        if not ad_ids:
            return []
        ph = ",".join("?" * len(ad_ids))
        return self.q(f"SELECT * FROM ad.ads WHERE ad_id IN ({ph}) ORDER BY ad_id", ad_ids)

    def peer_ads(self, campaign_id: str) -> list[dict]:
        return self.q("SELECT * FROM ad.ads WHERE campaign_id = ? AND ad_source = 'peer' ORDER BY ad_id",
                      (campaign_id,))

    def peer_deliveries(self, ad_ids: list[str]) -> list[dict]:
        if not ad_ids:
            return []
        ph = ",".join("?" * len(ad_ids))
        return self.q(f"""
            SELECT d.*, s.region, s.audience, s.case_id AS scope_case
            FROM dr.delivery_report d JOIN cs.case_scopes s ON s.scope_id = d.scope_id
            WHERE d.ad_id IN ({ph}) AND s.case_id IS NULL ORDER BY d.delivery_id""", ad_ids)

    def ab_rows(self, delivery_ids: list[str], as_of: str) -> list[dict]:
        """Every row of each comparison that touches one of these deliveries, with arm-delivery eligibility."""
        if not delivery_ids:
            return []
        ph = ",".join("?" * len(delivery_ids))
        return self.q(f"""
            SELECT t.*, d.ad_id, d.scope_id, d.spend_usd, s.case_id AS scope_case, s.eligible
            FROM ab.ab_tests t
            JOIN dr.delivery_report d ON d.delivery_id = t.delivery_id
            JOIN cs.case_scopes s ON s.scope_id = d.scope_id
            WHERE t.reported_on <= ? AND t.comparison_id IN (
                SELECT comparison_id FROM ab.ab_tests WHERE delivery_id IN ({ph}))
            ORDER BY t.comparison_id, t.arm_id, t.delivery_id""", [as_of, *delivery_ids])

    def segments(self, delivery_ids: list[str], as_of: str) -> list[dict]:
        if not delivery_ids:
            return []
        ph = ",".join("?" * len(delivery_ids))
        return self.q(f"""SELECT * FROM vs.video_segment_metrics WHERE delivery_id IN ({ph}) AND reported_on <= ?
                          ORDER BY delivery_id, segment_start_ms""", [*delivery_ids, as_of])

    def delivery(self, delivery_id: str) -> dict | None:
        rows = self.q("SELECT * FROM dr.delivery_report WHERE delivery_id = ?", (delivery_id,))
        return rows[0] if rows else None


_LOCAL = threading.local()


def default_db() -> DB:
    """This thread's DB (created on first use). Never share a DB across threads."""
    db = getattr(_LOCAL, "db", None)
    if db is None:
        db = _LOCAL.db = DB()
    return db


# ------------------------------------------------------------------------------------------------
# Metric helpers (pure)
# ------------------------------------------------------------------------------------------------

def strict_in_force(versions: list[dict], as_of: str) -> dict | None:
    """D7: latest version with effective_on <= as_of and reported_on <= as_of."""
    ok = [v for v in versions if v["effective_on"] <= as_of and v["reported_on"] <= as_of]
    return max(ok, key=lambda v: (v["effective_on"], v["reported_on"])) if ok else None


def pool_outcomes(rows: list[dict | None], deadline: str) -> OutcomeSnapshot:
    present = [r for r in rows if r]
    ids = [r["report_id"] for r in present]
    if len(present) < len(rows) or not rows:
        status, count = "unavailable", None
    elif any(r["count"] is None for r in present):
        status, count = "pending", None
    else:
        status, count = "confirmed", sum(r["count"] for r in present)
    settles = max((r["settles_on"] for r in present if r["count"] is None and r["settles_on"]), default=None)
    defs = [r["measurement_definition"] for r in present if r.get("measurement_definition")]
    return OutcomeSnapshot(report_ids=ids, count=count, status=status, settles_on=settles,
                           settles_by_deadline=(settles <= deadline) if settles else None,
                           measurement_definition=" | ".join(defs) or None)


def pool_secondary(rows: list[dict | None], op: str, limit: float, deadline: str) -> SecondarySnapshot:
    present = [r for r in rows if r]
    ids = [r["report_id"] for r in present]
    window = present[0]["window_days"] if present else None
    settles = max((r["settles_on"] for r in present if r["numerator"] is None and r["settles_on"]), default=None)
    den = sum(r["denominator"] or 0 for r in present) if present else None
    if len(present) < len(rows) or not rows:
        status, num, val = "unavailable", None, None
    elif any(r["numerator"] is None for r in present):
        status, num, val = "pending", None, None
    else:
        num = sum(r["numerator"] for r in present)
        if not den:
            status, val = "unavailable", None      # zero denominator: no usable value
        else:
            status, val = "confirmed", 100.0 * num / den
    meets = passes(val, op, limit) if status == "confirmed" else None
    return SecondarySnapshot(report_ids=ids, numerator=num, denominator=den if present else None,
                             value_pct=r2(val), status=status, meets_limit=meets, window_days=window,
                             settles_on=settles, settles_by_deadline=(settles <= deadline) if settles else None)


def primary_metric(req: Request, spend: float, outcome: OutcomeSnapshot, value_per_outcome: float | None) -> MetricValue:
    obj = req.objective
    unit = "count" if obj == "max_confirmed_outcomes" else "USD"
    if outcome.status != "confirmed":
        return MetricValue(name=obj, value=None, unit=unit, status=outcome.status)
    n = outcome.count
    if obj == "cost_per_outcome":
        if not n:
            return MetricValue(name=obj, value=None, unit=unit, status="unavailable")
        return MetricValue(name=obj, value=r2(spend / n), unit=unit, status="confirmed")
    if obj == "net_value":
        if value_per_outcome is None:
            return MetricValue(name=obj, value=None, unit=unit, status="unavailable")
        net = n * (value_per_outcome - (req.incentive_cost_usd or 0.0)) - spend
        return MetricValue(name=obj, value=r2(net), unit=unit, status="confirmed")
    return MetricValue(name=obj, value=n, unit=unit, status="confirmed")


def value_for_pair(req: Request, limit: dict | None, stated: dict[str, float] | None, ad_id: str):
    """Value per outcome for net_value, in Schema §5.6 order: CSV, question text (S2), signed reason terms."""
    if req.objective != "net_value":
        return None, None
    if req.outcome_value_usd is not None:
        return req.outcome_value_usd, "csv"
    if stated and ad_id in stated:
        return stated[ad_id], "question (S2)"
    if limit and limit.get("reason"):
        m = CONTRIBUTION_RE.search(limit["reason"])
        if m and not re.search(r"not approved for the current", limit["reason"], re.I):
            return float(m.group(1).replace(",", "")), f"ad-limit reason {limit['limit_id']}"
    return None, None


def finish_candidate(c: Candidate, req: Request, limit_row: dict | None, stated: dict[str, float] | None,
                     scope: ScopeInfo) -> Candidate:
    """(Re)compute value, primary metric, proof (P3), caps and blocks for one candidate."""
    v, src = value_for_pair(req, limit_row, stated, c.ad_id)
    prim = primary_metric(req, c.spend_usd, c.outcome, v)
    proven = (prim.status == "confirmed" and prim.value is not None
              and c.secondary.status == "confirmed" and c.secondary.meets_limit is True)
    caps = [x for x in (scope.room_usd, c.ad_limit.max_spend_usd if c.ad_limit else None) if x is not None]
    pair_cap = min(caps) if caps else None
    blocks = []
    if scope.status == "closed":
        blocks.append(f"{scope.scope_id} is closed ($0 scope cap)")
    if c.ad_limit and c.ad_limit.max_spend_usd == 0:
        blocks.append(f"{c.ad_limit.limit_id} in force allows $0")
    if prim.status != "confirmed" or prim.value is None:
        why = {"pending": f"primary pending (settles {c.outcome.settles_on})"}.get(prim.status, f"primary {prim.status}")
        blocks.append(why)
    if c.secondary.status != "confirmed":
        blocks.append(f"secondary {c.secondary.status}"
                      + (f" (settles {c.secondary.settles_on})" if c.secondary.settles_on else ""))
    elif c.secondary.meets_limit is False:
        blocks.append(f"secondary {c.secondary.value_pct}% fails the {req.secondary_operator} "
                      f"{req.secondary_limit_pct:g}% limit")
    return c.model_copy(update=dict(value_per_outcome_usd=v, value_source=src, primary=prim, proven=proven,
                                    pair_cap_usd=pair_cap, blocks=blocks))


# ------------------------------------------------------------------------------------------------
# S1: build_case_file
# ------------------------------------------------------------------------------------------------

HINT_FIELDS = ["country", "region", "audience", "language", "platform", "channel", "device", "os", "age_band"]


def _ineligible_hint(s: dict, eligible: list[dict]) -> str:
    diffs = []
    for f in HINT_FIELDS:
        vals = {e[f] for e in eligible}
        if s[f] not in vals:
            diffs.append(f"{f} {s[f]!r} vs eligible {sorted(map(str, vals))}")
    return ("differs from the eligible scopes: " + "; ".join(diffs)) if diffs else \
        "marked ineligible in case_scopes (same dimensions as an eligible scope; city name alone is not enough)"


def build_case_file(case_id: str, db: DB | None = None, stated_values: dict[str, float] | None = None) -> CaseFile:
    db = db or default_db()
    if case_id not in db.requests:
        raise KeyError(f"unknown case_id {case_id}")
    req = db.requests[case_id]
    a, dl = req.as_of, req.decision_deadline
    brief = db.briefs[req.campaign_id]
    notes: list[str] = []

    # Scopes
    raw_scopes = db.scopes(case_id)
    elig_raw = [s for s in raw_scopes if s["eligible"] == 1]
    scopes: list[ScopeInfo] = []
    for s in raw_scopes:
        dims = {f: s[f] for f in HINT_FIELDS}
        if s["eligible"] != 1:
            scopes.append(ScopeInfo(scope_id=s["scope_id"], eligible=False, max_spend_usd=s["max_spend_usd"],
                                    status="ineligible", room_usd=None, room_source=None,
                                    ineligible_reason_hint=_ineligible_hint(s, elig_raw), **dims))
        elif s["max_spend_usd"] == 0:
            scopes.append(ScopeInfo(scope_id=s["scope_id"], eligible=True, max_spend_usd=0.0, status="closed",
                                    room_usd=0.0, room_source="scope cap",
                                    ineligible_reason_hint="eligible but closed: $0 scope cap", **dims))
        elif s["max_spend_usd"] is None:
            scopes.append(ScopeInfo(scope_id=s["scope_id"], eligible=True, max_spend_usd=None, status="open",
                                    room_usd=brief.total_budget_usd,
                                    room_source=f"brief total budget (D10, {brief.campaign_id})",
                                    ineligible_reason_hint=None, **dims))
        else:
            scopes.append(ScopeInfo(scope_id=s["scope_id"], eligible=True, max_spend_usd=s["max_spend_usd"],
                                    status="open", room_usd=s["max_spend_usd"], room_source="scope cap",
                                    ineligible_reason_hint=None, **dims))
    scope_by_id = {s.scope_id: s for s in scopes}

    # Deliveries and their latest snapshots
    dels = db.case_deliveries(case_id)
    del_ids = [d["delivery_id"] for d in dels]
    outs = db.latest_outcomes(del_ids, a, req.success_event)
    secs = db.latest_secondary(del_ids, a, req.secondary_metric)
    op, lim = req.secondary_operator, req.secondary_limit_pct

    # Ad limits
    versions_by_pair: dict[tuple, list[dict]] = defaultdict(list)
    for v in db.ad_limit_versions(case_id):
        versions_by_pair[(v["ad_id"], v["scope_id"])].append(v)
    reason_texts = {v["limit_id"]: v["reason"] for vs in versions_by_pair.values() for v in vs if v["reported_on"] <= a}
    limit_pairs = {v["limit_id"]: f"{v['ad_id']}@{v['scope_id']}"
                   for vs in versions_by_pair.values() for v in vs if v["reported_on"] <= a}

    # Candidates: delivered (ad, scope) pairs in eligible scopes
    by_pair: dict[tuple, list[dict]] = defaultdict(list)
    others: list[OtherDelivery] = []
    for d in dels:
        if d["eligible"] == 1:
            by_pair[(d["ad_id"], d["scope_id"])].append(d)
        else:
            o, s = outs.get(d["delivery_id"]), secs.get(d["delivery_id"])
            os_ = pool_outcomes([o], dl)
            ss = pool_secondary([s], op, lim, dl)
            others.append(OtherDelivery(delivery_id=d["delivery_id"], ad_id=d["ad_id"], scope_id=d["scope_id"],
                                        spend_usd=d["spend_usd"], outcome_report_id=o["report_id"] if o else None,
                                        outcome_count=os_.count, outcome_status=os_.status,
                                        secondary_report_id=s["report_id"] if s else None,
                                        secondary_value_pct=ss.value_pct, secondary_status=ss.status))
    candidates: list[Candidate] = []
    for (ad_id, scope_id), ds in sorted(by_pair.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        ids = [d["delivery_id"] for d in ds]
        vers = versions_by_pair.get((ad_id, scope_id), [])
        inforce = strict_in_force(vers, a)
        ad_limit = None
        if inforce:
            ad_limit = AdLimitInForce(
                limit_id=inforce["limit_id"], max_spend_usd=inforce["max_spend_usd"],
                remaining_capacity=inforce["remaining_capacity"], effective_on=inforce["effective_on"],
                reported_on=inforce["reported_on"], reason=inforce["reason"],
                flags=reason_flags(inforce["reason"], inforce["max_spend_usd"], inforce["remaining_capacity"]),
                versions_visible=sum(1 for v in vers if v["reported_on"] <= a), versions_total=len(vers))
        vstarts = [d["video_starts"] for d in ds if d["video_starts"] is not None]
        c = Candidate(
            ad_id=ad_id, scope_id=scope_id, delivery_ids=ids,
            impressions=sum(d["impressions"] or 0 for d in ds), clicks=sum(d["clicks"] or 0 for d in ds),
            video_starts=sum(vstarts) if vstarts else None, spend_usd=r2(sum(d["spend_usd"] for d in ds)),
            outcome=pool_outcomes([outs.get(i) for i in ids], dl),
            secondary=pool_secondary([secs.get(i) for i in ids], op, lim, dl),
            primary=MetricValue(name=req.objective, value=None, unit="", status="unavailable"),
            ad_limit=ad_limit, pair_cap_usd=None, proven=False, blocks=[])
        candidates.append(finish_candidate(c, req, inforce, stated_values, scope_by_id[scope_id]))

    for s in scopes:
        if s.status == "open" and s.max_spend_usd is None:
            capped = [c for c in candidates if c.scope_id == s.scope_id and c.ad_limit]
            notes.append(f"{s.scope_id} has no scope cap; room is bounded by the brief's total budget "
                         f"(${brief.total_budget_usd:g}, D10)" + ("" if not capped else " and by its ad-limits")
                         + ". The request budget binds first.")

    # Ads (campaign ads delivered in the case, plus the campaign's peer ads)
    peer_raw = db.peer_ads(req.campaign_id)
    ad_ids = sorted({d["ad_id"] for d in dels} | {p["ad_id"] for p in peer_raw})
    ads = []
    for row in db.ads(ad_ids):
        paths = media_paths(row["media_path"])
        ads.append(AdInfo(ad_id=row["ad_id"], ad_source=row["ad_source"], brand=row["brand"], cta=row["cta"],
                          ad_copy=row["ad_copy"], media_kind=media_kind(paths),
                          media=[db.media_file(p) for p in paths]))
    ad_by_id = {x["ad_id"]: x for x in db.ads(ad_ids)}

    # Peer deliveries (benchmark only, never bookable)
    peer_dels_raw = db.peer_deliveries([p["ad_id"] for p in peer_raw])
    peer_ids = [d["delivery_id"] for d in peer_dels_raw]
    peer_outs = db.latest_outcomes(peer_ids, a, None)
    peer_deliveries = [PeerDelivery(
        delivery_id=d["delivery_id"], ad_id=d["ad_id"], scope_id=d["scope_id"], region=d["region"],
        audience=d["audience"], spend_usd=d["spend_usd"], impressions=d["impressions"] or 0, clicks=d["clicks"] or 0,
        outcomes=[{k: o[k] for k in ("report_id", "event", "count", "reported_on", "settles_on",
                                     "measurement_definition")} for o in peer_outs.get(d["delivery_id"], [])])
        for d in peer_dels_raw]

    # A/B comparisons touching the case's eligible deliveries (D9)
    elig_ids = [d["delivery_id"] for d in dels if d["eligible"] == 1]
    ab = db.ab_rows(elig_ids, a)
    arm_dels = sorted({r["delivery_id"] for r in ab})
    ab_outs = db.latest_outcomes(arm_dels, a, req.success_event)
    ab_secs = db.latest_secondary(arm_dels, a, req.secondary_metric)
    comps: dict[str, list[dict]] = defaultdict(list)
    for r in ab:
        comps[r["comparison_id"]].append(r)
    comparisons = []
    for cid, rows in comps.items():
        arms = []
        for arm_id in sorted({r["arm_id"] for r in rows}):
            ar = [r for r in rows if r["arm_id"] == arm_id]
            inc = [r for r in ar if r["scope_case"] == case_id and r["eligible"] == 1]
            exc = [r for r in ar if r not in inc]
            ids = [r["delivery_id"] for r in inc]
            o = pool_outcomes([ab_outs.get(i) for i in ids], dl)
            s = pool_secondary([ab_secs.get(i) for i in ids], op, lim, dl)
            spend = r2(sum(r["spend_usd"] for r in inc))
            v = req.outcome_value_usd if req.objective == "net_value" else None
            arms.append(ArmSummary(
                arm_id=arm_id, delivery_ids=ids, excluded_delivery_ids=[r["delivery_id"] for r in exc],
                ad_ids=sorted({r["ad_id"] for r in inc}), scope_ids=sorted({r["scope_id"] for r in inc}),
                spend_usd=spend, outcome_report_ids=o.report_ids, outcomes=o.count, outcome_status=o.status,
                primary=primary_metric(req, spend, o, v), secondary_report_ids=s.report_ids,
                numerator=s.numerator, denominator=s.denominator, secondary_value_pct=s.value_pct,
                secondary_status=s.status, meets_limit=s.meets_limit,
                assignment_method=ar[0]["assignment_method"], changed_element=ar[0]["changed_element"],
                held_fixed=ar[0]["held_fixed"]))
        unbalanced = any(x.excluded_delivery_ids for x in arms)
        comparisons.append(Comparison(comparison_id=cid, reported_on=max(r["reported_on"] for r in rows),
                                      arms=arms, arm_unbalanced_after_eligibility_filter=unbalanced))
        if unbalanced:
            notes.append(f"{cid}: ineligible deliveries were dropped from an arm (D9); the arms are no longer "
                         "spend-balanced, so weaken any conclusion drawn from it.")

    # Video segment availability (client and peer deliveries)
    seg_rows = db.segments(del_ids + peer_ids, a)
    seg_by_del: dict[str, list[str]] = defaultdict(list)
    for r in seg_rows:
        seg_by_del[r["delivery_id"]].append(r["segment_report_id"])
    ad_of = {d["delivery_id"]: d["ad_id"] for d in dels + peer_dels_raw}
    video = []
    for did, segs in seg_by_del.items():
        _, dur = db.video_duration(ad_by_id.get(ad_of[did], {}).get("media_path"))
        video.append(VideoAvailability(delivery_id=did, ad_id=ad_of[did], segment_report_ids=segs,
                                       video_duration_s=dur))

    return CaseFile(request=req, brief=brief, scopes=scopes, candidates=candidates, other_deliveries=others,
                    ads=ads, peer_deliveries=peer_deliveries, comparisons=comparisons, video=video,
                    reason_texts=reason_texts, limit_pairs=limit_pairs, notes=notes)


def apply_stated_values(cf: CaseFile, stated: dict[str, float]) -> CaseFile:
    """Recompute net-value metrics after S2 supplies per-ad values from the question text (G2-checked)."""
    if cf.request.objective != "net_value" or not stated:
        return cf
    req = cf.request
    scope_by_id = {s.scope_id: s for s in cf.scopes}
    new = []
    for c in cf.candidates:
        lim_row = None
        if c.ad_limit:
            lim_row = {"limit_id": c.ad_limit.limit_id, "reason": c.ad_limit.reason}
        new.append(finish_candidate(c, req, lim_row, stated, scope_by_id[c.scope_id]))
    return cf.model_copy(update={"candidates": new})


def build_context(cf: CaseFile, db: DB | None = None, interpretation=None) -> CaseContext:
    db = db or default_db()
    req = cf.request
    a = req.as_of
    case_dels = {c_id for c in cf.candidates for c_id in c.delivery_ids} | {o.delivery_id for o in cf.other_deliveries}
    peer_dels = {p.delivery_id for p in cf.peer_deliveries}
    scope_ids = {s.scope_id for s in cf.scopes}
    limit_ids = {v["limit_id"] for v in db.ad_limit_versions(req.case_id) if v["reported_on"] <= a}
    reports = db.visible_report_ids(sorted(case_dels | peer_dels), a)
    segs = {s for v in cf.video for s in v.segment_report_ids}
    return CaseContext(
        case_id=req.case_id, campaign_id=req.campaign_id, as_of=a, decision_deadline=req.decision_deadline,
        budget_usd=req.budget_usd, scope_ids=frozenset(scope_ids),
        eligible_scope_ids=frozenset(s.scope_id for s in cf.scopes if s.eligible),
        delivery_ids=frozenset(case_dels),
        eligible_delivery_ids=frozenset(i for c in cf.candidates for i in c.delivery_ids),
        peer_ad_ids=frozenset(x.ad_id for x in cf.ads if x.ad_source == "peer"),
        peer_delivery_ids=frozenset(peer_dels), ad_ids=frozenset(x.ad_id for x in cf.ads),
        limit_ids=frozenset(limit_ids), report_ids=frozenset(reports),
        comparison_ids=frozenset(c.comparison_id for c in cf.comparisons), segment_ids=frozenset(segs),
        candidate_pairs=frozenset((c.ad_id, c.scope_id) for c in cf.candidates),
        case_file=cf, interpretation=interpretation)
