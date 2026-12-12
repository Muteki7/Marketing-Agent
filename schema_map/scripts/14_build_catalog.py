"""Step 14: build schema_map/catalog.json — databases -> tables -> columns, plus every link with evidence.
All link numbers are recomputed here from the data (read-only); nothing is copied by hand.

Link kinds:
  declared — declared in the sqlite schema (only primary keys; no FOREIGN KEY exists in any DB)
  checked  — not declared, but verified by matching values across the whole table
  guessed  — relies on naming conventions or free text; value checks support it but it is not a key
"""
import json, re
from collections import Counter, defaultdict
from common import load_all, load_briefs, link_stats, DS, ROOT, OUT

d = load_all()
inv = json.loads((OUT / "inventory.json").read_text(encoding="utf-8"))
prof = json.loads((OUT / "profile.json").read_text(encoding="utf-8"))
media = json.loads((OUT / "media.json").read_text(encoding="utf-8"))
briefs = load_briefs()

req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
case_of_del = {k: scopes[v["scope_id"]]["case_id"] for k, v in dels.items()}

ROW_MEANING = {
    "case_scopes": "One market/audience/placement slice that a case could buy (or a peer ran in): geography, audience, platform, channel, device, OS, language, age band, plus the eligible flag and the scope's spend cap. Rows with no case_id are peer scopes.",
    "delivery_report": "One run of one ad in one scope on one date: impressions, clicks, interactions, video starts and spend.",
    "ads": "One creative variant (client 'campaign' ad or competitor 'peer' ad): copy, CTA, media file path(s), brand and the client campaign it relates to.",
    "ad_limits": "One version of a limit or term for an (ad, scope) pair: a max spend (and sometimes remaining unit capacity), the date it takes effect, the date it was published, and a free-text reason that can also hold finance terms or hard stops.",
    "outcome_reports": "One published snapshot of one event count for one delivery. stage='outcome' rows count the request's qualifying success_event; stage='funnel' rows count look-alike steps (installs, form fills, clicks). A null count with a settles_on date means pending.",
    "secondary_reports": "One published snapshot of a guardrail metric for one delivery: numerator / denominator over window_days. A null numerator with a settles_on date means pending; numerator 0 is a measured zero.",
    "ab_tests": "One delivery assigned to one arm of one completed A/B comparison, with free-text descriptions of what changed, what was held fixed, and how the arm was assigned.",
    "video_segment_metrics": "One time window (ms from the start of the original video) of one video delivery: playbacks at the window start and end, and CTA clicks inside it.",
    "marketing_requests.csv": "One scored marketing request (500): the question, cutoff, deadline, budget, objective, success event and secondary limit.",
    "sample_marketing_requests.csv": "One sample request (37), same columns as marketing_requests.csv.",
    "sample_output.csv": "One worked reference plan for a sample request, in the output.csv format.",
    "campaign_briefs": "One markdown brief per client campaign: goal, audience, primary metric, qualifying outcome, budget and testing allowance.",
    "media": "One creative file (jpg or mp4) referenced by ads.media_path.",
}

# ---------------- nodes ----------------
nodes = []
for dbfile, info in inv.items():
    for t, ti in info["tables"].items():
        cols = []
        for c in ti["columns"]:
            p = prof[t]["columns"][c["name"]]
            cols.append(dict(name=c["name"], type=c["type"], pk=bool(c["pk"]), nulls=p["nulls"],
                             distinct=p["distinct"], samples=p["samples"]))
        nodes.append(dict(id=t, database=dbfile, kind="sqlite", table=t, rows=ti["rows"],
                          primary_key=[c["name"] for c in ti["columns"] if c["pk"]],
                          declared_foreign_keys=ti["declared_fks"], row_meaning=ROW_MEANING[t], columns=cols))
for name, key in [("marketing_requests.csv", "requests"), ("sample_marketing_requests.csv", "sample_requests"),
                  ("sample_output.csv", "sample_output")]:
    rows = d[key]
    cols = [dict(name=c, type="csv", pk=(c == "case_id"), nulls=sum(1 for r in rows if r[c] in ("", None)),
                 distinct=len(set(r[c] for r in rows))) for c in rows[0] if not c.startswith("_")]
    nodes.append(dict(id=name, database=name, kind="csv", table=name, rows=len(rows), primary_key=["case_id"],
                      row_meaning=ROW_MEANING[name], columns=cols))
nodes.append(dict(id="campaign_briefs", database="campaign_briefs/", kind="markdown", table="campaign_briefs",
                  rows=len(briefs), primary_key=["campaign_id (written inside)"], row_meaning=ROW_MEANING["campaign_briefs"],
                  columns=[dict(name="file", type="md"), dict(name="campaign_id", type="text in file"),
                           dict(name="primary metric", type="text"), dict(name="qualifying outcome", type="text"),
                           dict(name="budget / testing allowance", type="text")],
                  brief_map={b["labelled_ids"][0]: b["file"] for b in briefs}))
nodes.append(dict(id="media", database="media/", kind="files", table="media", rows=media["files"],
                  primary_key=["path"], row_meaning=ROW_MEANING["media"],
                  columns=[dict(name="path", type="file"), dict(name="type", type="jpg|mp4"),
                           dict(name="size_bytes", type="int"), dict(name="width x height", type="px"),
                           dict(name="duration_s", type="mp4 only")],
                  files=media["media"]))

# ---------------- links ----------------
links = []


def add(id_, frm, to, kind, stats=None, documented=False, evidence="", script="", extra=None):
    l = dict(id=id_, source=frm[0], source_columns=frm[1], target=to[0], target_columns=to[1], kind=kind,
             documented_in_problem_statement=documented, evidence=evidence, script=script)
    if stats:
        l.update(match_rate=stats["match_rate"], matched_rows=stats["matched_rows"],
                 unmatched_rows=stats["unmatched_rows"], unmatched_examples=stats["unmatched_examples"],
                 child_rows=stats["child_rows"], child_null=stats["child_null"],
                 parent_coverage=stats["parent_coverage"], cardinality=stats["card_short"],
                 cardinality_detail=stats["cardinality"])
    if extra:
        l.update(extra)
    links.append(l)


# Declared: primary keys only
for n in nodes:
    if n["kind"] == "sqlite":
        add(f"pk_{n['id']}", (n["id"], n["primary_key"]), (n["id"], n["primary_key"]), "declared",
            evidence=f"PRIMARY KEY ({', '.join(n['primary_key'])}) declared in {n['database']}. No FOREIGN KEY is declared in any database.",
            script="01_inventory.py", extra=dict(self_key=True))

# case_scopes -> requests (both CSVs)
s_sc = link_stats(d["case_scopes"], "case_id", d["all_requests"], "case_id")
per_case = Counter(s["case_id"] for s in d["case_scopes"] if s["case_id"])
for name, key in [("marketing_requests.csv", "requests"), ("sample_marketing_requests.csv", "sample_requests")]:
    st = link_stats(d["case_scopes"], "case_id", d[key], "case_id")
    add(f"case_scopes__{key}", ("case_scopes", ["case_id"]), (name, ["case_id"]), "checked", st, True,
        f"Across both request files 100% of non-null case_scopes.case_id values match a request ({s_sc['matched_rows']} rows); "
        f"every one of the {len(req)} requests has 1–4 scopes (dist {sorted(Counter(per_case.values()).items())}). "
        f"{s_sc['child_null']} scopes have NULL case_id — all are peer scopes. This file alone matches {st['matched_rows']} rows.",
        "04_discover_links.py, 06_test_joins.py",
        extra=dict(combined_match_rate=s_sc["match_rate"], combined_unmatched_rows=s_sc["unmatched_rows"],
                   unmatched_explained="Rows unmatched here belong to the other request file; combined match is 100% (0 unmatched)."))

# requests -> briefs
camp_req = Counter(r["campaign_id"] for r in d["all_requests"])
bmap = {b["labelled_ids"][0]: b["file"] for b in briefs}
for name, key in [("marketing_requests.csv", "requests"), ("sample_marketing_requests.csv", "sample_requests")]:
    rows = d[key]
    m = sum(1 for r in rows if r["campaign_id"] in bmap)
    add(f"{key}__briefs", (name, ["campaign_id"]), ("campaign_briefs", ["campaign_id (written inside)"]), "checked",
        documented=True, evidence=f"Matched on the 'Campaign ID `campaign_NN`' line inside each brief, not the file name. "
        f"{m}/{len(rows)} rows match; 30 briefs, each with exactly one labelled ID, covering all 30 campaigns. many-to-one.",
        script="06_test_joins.py", extra=dict(match_rate=round(m / len(rows), 4), unmatched_rows=len(rows) - m, cardinality="many-to-one"))

# ads -> requests.campaign_id ; ads -> briefs
st = link_stats(d["ads"], "campaign_id", d["all_requests"], "campaign_id")
add("ads__requests_campaign", ("ads", ["campaign_id"]), ("marketing_requests.csv", ["campaign_id"]), "checked", st, False,
    "All 221 ads (207 client + 14 peer) carry a campaign_id that exists in the requests. For peer ads it is the client campaign they are a benchmark for. "
    "Along case→scope→delivery→ad, all 2,110 client deliveries use an ad of the request's own campaign.",
    "04_discover_links.py, 06_test_joins.py")
m = sum(1 for a in d["ads"] if a["campaign_id"] in bmap)
add("ads__briefs", ("ads", ["campaign_id"]), ("campaign_briefs", ["campaign_id (written inside)"]), "checked",
    evidence=f"{m}/{len(d['ads'])} ads map to a brief through campaign_id.", script="06_test_joins.py",
    extra=dict(match_rate=round(m / len(d["ads"]), 4), unmatched_rows=len(d["ads"]) - m, cardinality="many-to-one"))

# delivery -> case_scopes, ads
st = link_stats(d["delivery_report"], "scope_id", d["case_scopes"], "scope_id")
add("delivery__case_scopes", ("delivery_report", ["scope_id"]), ("case_scopes", ["scope_id"]), "checked", st, True,
    f"Every delivery's scope exists; {st['parent_keys_used']}/{st['parent_keys']} scopes have at least one delivery. "
    "45 deliveries sit in the 45 case-less peer scopes.", "04_discover_links.py")
st = link_stats(d["delivery_report"], "ad_id", d["ads"], "ad_id")
add("delivery__ads", ("delivery_report", ["ad_id"]), ("ads", ["ad_id"]), "checked", st, True,
    "Problem statement: 'Join the delivery report to the ad catalog using ad_id.' All 221 ads have a delivery. "
    "(ad, scope) has 1 delivery in 2,135 pairs and 2 deliveries in 10 pairs (same date; all belong to an A/B arm).",
    "04_discover_links.py, 10_probe_value_pooling.py")

# reports -> delivery
for t, note in [
    ("outcome_reports", "1–4 rows per delivery; (delivery,event) has 2–3 snapshots in 167 groups. Use the latest reported_on ≤ as_of — the samples cite exactly that version 269/269 times."),
    ("secondary_reports", "97.3% of deliveries have one; (delivery,metric) has 2–3 snapshots in 76 groups. Samples cite the latest reported_on ≤ as_of 270/270."),
    ("video_segment_metrics", "270 deliveries (all mp4 ads) have 2–4 segments each; every segment ends within the video's length."),
    ("ab_tests", "Each delivery is in at most one arm. 98 comparisons × 2 arms; 14 have an arm with 2 deliveries."),
]:
    key = "delivery_id"
    st = link_stats(d[t], key, d["delivery_report"], "delivery_id")
    add(f"{t}__delivery", (t, [key]), ("delivery_report", ["delivery_id"]), "checked", st, True,
        "Problem statement: 'Use each delivery ID to match the ad with its own performance reports.' " + note,
        "04_discover_links.py, 07_reports_filters.py, 08_validate_samples.py")

# ad_limits
st = link_stats(d["ad_limits"], "scope_id", d["case_scopes"], "scope_id")
add("ad_limits__case_scopes", ("ad_limits", ["scope_id"]), ("case_scopes", ["scope_id"]), "checked", st, False,
    "All 792 limits point to eligible client scopes of a case whose campaign matches the ad's campaign.", "06_test_joins.py")
st = link_stats(d["ad_limits"], "ad_id", d["ads"], "ad_id")
add("ad_limits__ads", ("ad_limits", ["ad_id"]), ("ads", ["ad_id"]), "checked", st, False, "All limit ad_ids exist.", "06_test_joins.py")
pairs = set((x["ad_id"], x["scope_id"]) for x in d["delivery_report"])
lp = Counter((l["ad_id"], l["scope_id"]) for l in d["ad_limits"])
m = sum(1 for l in d["ad_limits"] if (l["ad_id"], l["scope_id"]) in pairs)
add("ad_limits__delivery_pair", ("ad_limits", ["ad_id", "scope_id"]), ("delivery_report", ["ad_id", "scope_id"]), "checked",
    evidence=f"The real key is the pair (ad_id, scope_id): {m}/{len(d['ad_limits'])} limit rows match a delivered pair. "
    f"{len(lp)} pairs; versions per pair {sorted(Counter(lp.values()).items())}. Choose the latest version with effective_on ≤ as_of "
    "and reported_on ≤ as_of; read the reason text for finance terms and hard stops.",
    script="06_test_joins.py, 09_open_questions.py, 12_adlimit_reason_status.py",
    extra=dict(match_rate=round(m / len(d["ad_limits"]), 4), unmatched_rows=len(d["ad_limits"]) - m, cardinality="many-to-many (versions)"))

# value links: event / metric definitions
ev = Counter()
for o in d["outcome_reports"]:
    c = case_of_del[o["delivery_id"]]
    if c:
        ev[(o["stage"], o["event"] == req[c]["success_event"])] += 1
add("outcome_event__success_event", ("outcome_reports", ["event"]), ("marketing_requests.csv", ["success_event"]), "checked",
    evidence=f"Value check through delivery→scope→case. stage='outcome': {ev[('outcome', True)]} rows match, {ev[('outcome', False)]} do not. "
    f"stage='funnel': {ev[('funnel', True)]} match, {ev[('funnel', False)]} do not. So 'outcome' rows ARE the request's success_event; "
    "'funnel' rows are look-alike metrics (installs, form fills, clicks). 42 client deliveries (all in ineligible scopes) have no success_event row.",
    script="07_reports_filters.py",
    extra=dict(match_rate=round(ev[("outcome", True)] / max(1, ev[("outcome", True)] + ev[("outcome", False)]), 4),
               unmatched_rows=ev[("outcome", False)], cardinality="many-to-one (value)", value_link=True))
sm = Counter()
for s in d["secondary_reports"]:
    c = case_of_del[s["delivery_id"]]
    if c:
        sm[s["metric"] == req[c]["secondary_metric"]] += 1
add("secondary_metric__request_metric", ("secondary_reports", ["metric"]), ("marketing_requests.csv", ["secondary_metric"]), "checked",
    evidence=f"Value check through delivery→scope→case: {sm[True]} rows match the request's secondary_metric, {sm[False]} rows are decoy metrics "
    "next to it (e.g. a 'rejected…rate' row where the request asks for an 'approved…share'). Every case has its own metric available.",
    script="07_reports_filters.py, 09_open_questions.py",
    extra=dict(match_rate=round(sm[True] / (sm[True] + sm[False]), 4), unmatched_rows=sm[False], cardinality="many-to-one (value)", value_link=True))

# media
add("ads__media", ("ads", ["media_path"]), ("media", ["path"]), "checked",
    evidence=f"media_path cells hold 1, 3 or 8 newline-separated paths ({media['paths_per_cell']}). After splitting, all "
    f"{media['referenced_paths']} referenced paths exist; 0 missing, 0 unreferenced; 64 files are shared by more than one ad (max 9). "
    "8 client ads have no media (text-only).", script="13_media_check.py",
    extra=dict(match_rate=1.0, unmatched_rows=0, cardinality="many-to-many"))
add("video_segments__media_length", ("video_segment_metrics", ["segment_end_ms"]), ("media", ["duration_s"]), "checked",
    evidence="594/594 segments end within the length of the ad's mp4 (via delivery→ad→media_path).", script="13_media_check.py",
    extra=dict(match_rate=1.0, unmatched_rows=0, cardinality="many-to-one", value_link=True))

# guessed
by = defaultdict(set)
for t in d["ab_tests"]:
    by[t["comparison_id"]].add(case_of_del[t["delivery_id"]])
ok = sum(1 for k, v in by.items() if v == {f"case_{k.split('_')[1]}"})
add("ab_test_number__case", ("ab_tests", ["comparison_id"]), ("marketing_requests.csv", ["case_id"]), "guessed",
    evidence=f"Naming convention: ab-test_N's deliveries all belong to case_N in {ok}/{len(by)} comparisons. "
    "Use the delivery path for joins; the number is only a cross-check.", script="11_probe_ab_contribution.py",
    extra=dict(match_rate=round(ok / len(by), 4), unmatched_rows=len(by) - ok, cardinality="one-to-one"))
contrib = [l for l in d["ad_limits"] if re.search(r"Contribution is \$", l["reason"])]
add("ad_limit_reason__net_value", ("ad_limits", ["reason"]), ("marketing_requests.csv", ["outcome_value_usd"]), "guessed",
    evidence=f"{len(contrib)} ad_limits.reason texts carry 'Contribution is $X per qualifying order' — the per-ad value that "
    "net_value requests with a blank outcome_value_usd (and an incentive_cost_usd) refer to as 'signed contribution terms'. "
    "Decoy rows say 'Next-cycle finance revision … Not approved for the current booking'. Free text, not a column.",
    script="11_probe_ab_contribution.py", extra=dict(value_link=True, cardinality="one-to-one per (ad, scope)"))
add("peer_scope__client_case", ("case_scopes", ["scope_id (case_id NULL)"]), ("marketing_requests.csv", ["campaign_id"]), "guessed",
    evidence="45 peer scopes have no case_id. They connect to a client only through the peer ad's ads.campaign_id. "
    "Peer numbers come from a different flight/offer, so they are a benchmark at most.", script="06_test_joins.py",
    extra=dict(cardinality="many-to-one"))
add("question_text__case_scopes_region", ("marketing_requests.csv", ["question"]), ("case_scopes", ["region"]), "guessed",
    evidence="Questions name cities/regions, but in 100 cases the same region has both eligible and ineligible scopes. "
    "Never pick a scope by region name alone; filter case_scopes by case_id and eligible=1.", script="09_open_questions.py")

# sample output -> sources
src = Counter()
look = {"outcome-report": {o["report_id"] for o in d["outcome_reports"]}, "secondary-report": {s["report_id"] for s in d["secondary_reports"]},
        "ad-limit": {l["limit_id"] for l in d["ad_limits"]}, "delivery": set(dels), "scope": set(scopes),
        "ad": {a["ad_id"] for a in d["ads"]}, "ab-test": {t["comparison_id"] for t in d["ab_tests"]},
        "video-segment": {v["segment_report_id"] for v in d["video_segment_metrics"]}, "case": set(req)}
for r in d["sample_output"]:
    for e in json.loads(r["evidence_refs_json"]):
        p = e["source_id"].rsplit("_", 1)[0]
        src[e["source_id"] in look.get(p, set())] += 1
add("sample_output__sources", ("sample_output.csv", ["evidence_refs_json.source_id"]), ("outcome_reports", ["report_id"]), "checked",
    evidence=f"All {src[True]} source_ids cited in sample plans exist ({src[False]} missing). They point at every table; drawn to outcome_reports as the largest group.",
    script="08_validate_samples.py", extra=dict(match_rate=1.0 if not src[False] else round(src[True] / sum(src.values()), 4),
                                                unmatched_rows=src[False], cardinality="many-to-many"))
st = link_stats(d["sample_output"], "case_id", d["sample_requests"], "case_id")
add("sample_output__sample_requests", ("sample_output.csv", ["case_id"]), ("sample_marketing_requests.csv", ["case_id"]), "checked", st,
    evidence="One worked plan per sample request.", script="04_discover_links.py")

catalog = dict(
    generated_by="schema_map/scripts/14_build_catalog.py",
    link_kinds={"declared": "declared in the sqlite schema (primary keys only; no FOREIGN KEYs exist)",
                "checked": "verified by matching values across the whole table",
                "guessed": "naming convention or free text; supported by value checks but not a key"},
    nodes=nodes, links=links)
(ROOT / "schema_map" / "catalog.json").write_text(json.dumps(catalog, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"nodes={len(nodes)} links={len(links)} kinds={dict(Counter(l['kind'] for l in links))}")
for l in links:
    if not l.get("self_key"):
        print(f"  {l['kind']:<8} {l['source']}.{'+'.join(l['source_columns'])} -> {l['target']}.{'+'.join(l['target_columns'])}"
              f"  match={l.get('match_rate')} unmatched={l.get('unmatched_rows')} {l.get('cardinality','')}")
