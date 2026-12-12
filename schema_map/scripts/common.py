"""Shared read-only loaders for the schema-map scripts."""
import csv, re, sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
OUT = ROOT / "schema_map" / "out"
OUT.mkdir(parents=True, exist_ok=True)

DBS = {
    "ab_tests": "ab_tests.sqlite", "ad_limits": "ad_limits.sqlite", "ads": "ads.sqlite",
    "case_scopes": "case_scopes.sqlite", "delivery_report": "delivery_report.sqlite",
    "outcome_reports": "outcome_reports.sqlite", "secondary_reports": "secondary_reports.sqlite",
    "video_segment_metrics": "video_segment_metrics.sqlite",
}
CSVS = {"requests": "marketing_requests.csv", "sample_requests": "sample_marketing_requests.csv",
        "sample_output": "sample_output.csv"}


def ro(dbfile):
    return sqlite3.connect(f"file:{(DS / dbfile).as_posix()}?mode=ro", uri=True)


def load_table(t):
    con = ro(DBS[t])
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f'select * from "{t}"')]
    con.close()
    return rows


def load_csv(name):
    with open(DS / CSVS[name], encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_all():
    data = {t: load_table(t) for t in DBS}
    data.update({n: load_csv(n) for n in CSVS})
    # Both request files share columns; a combined view is handy.
    for r in data["requests"]:
        r["_set"] = "scored"
    for r in data["sample_requests"]:
        r["_set"] = "sample"
    data["all_requests"] = data["requests"] + data["sample_requests"]
    return data


BRIEF_ID_RE = re.compile(r"Campaign ID\*\*\s*`(campaign_\d+)`")


def load_briefs():
    """Return list of {file, campaign_ids_found, text}. Matches by the ID written inside the brief."""
    out = []
    for p in sorted((DS / "campaign_briefs").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        ids = re.findall(r"campaign_\d+", text)
        labelled = BRIEF_ID_RE.findall(text)
        out.append(dict(file=p.name, labelled_ids=labelled, all_ids=sorted(set(ids)), text=text))
    return out


def id_pattern(v):
    if not isinstance(v, str) or " " in v or len(v) > 40:
        return None
    m = re.fullmatch(r"([a-z][a-z\-]*)_\d+", v)
    return m.group(1) if m else None


def link_stats(child_rows, child_col, parent_rows, parent_col, child_filter=None):
    """Match rate + cardinality for child.child_col -> parent.parent_col."""
    crows = [r for r in child_rows if (child_filter is None or child_filter(r))]
    cvals = [r.get(child_col) for r in crows if r.get(child_col) not in (None, "")]
    pcount = Counter(r.get(parent_col) for r in parent_rows if r.get(parent_col) not in (None, ""))
    ccount = Counter(cvals)
    matched_rows = sum(1 for v in cvals if v in pcount)
    unmatched = sorted(set(v for v in cvals if v not in pcount))
    parents_used = sum(1 for k in pcount if k in ccount)
    max_parent_dup = max(pcount.values()) if pcount else 0
    max_child_per_key = max(ccount.values()) if ccount else 0
    left = "one" if max_parent_dup <= 1 else "many"
    right = "one" if max_child_per_key <= 1 else "many"
    return dict(
        child_rows=len(crows), child_nonnull=len(cvals), child_null=len(crows) - len(cvals),
        matched_rows=matched_rows, match_rate=round(matched_rows / len(cvals), 4) if cvals else None,
        unmatched_rows=len(cvals) - matched_rows, unmatched_examples=unmatched[:5],
        parent_keys=len(pcount), parent_keys_used=parents_used,
        parent_coverage=round(parents_used / len(pcount), 4) if pcount else None,
        cardinality=f"{left}-to-{right} (parent→child: max {max_child_per_key} child rows per key; "
                    f"parent key duplicated up to {max_parent_dup}x)",
        card_short=f"{left}-to-{right}",
    )
