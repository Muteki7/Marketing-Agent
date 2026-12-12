"""Step 8: use the worked samples as ground truth for which records/versions the reference answer used.
Writes schema_map/out/sample_validation.json. Prints < 100 lines."""
import json
from collections import Counter, defaultdict
from common import load_all, OUT

d = load_all()
req = {r["case_id"]: r for r in d["sample_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
ads = {a["ad_id"]: a for a in d["ads"]}
O = {o["report_id"]: o for o in d["outcome_reports"]}
S = {s["report_id"]: s for s in d["secondary_reports"]}
L = {l["limit_id"]: l for l in d["ad_limits"]}
AB = {t["comparison_id"] for t in d["ab_tests"]}
V = {v["segment_report_id"]: v for v in d["video_segment_metrics"]}
lookup = {"outcome-report": O, "secondary-report": S, "ad-limit": L, "delivery": dels, "scope": scopes,
          "ad": ads, "ab-test": AB, "video-segment": V, "case": req}

o_groups = defaultdict(list)
for o in O.values():
    o_groups[(o["delivery_id"], o["event"])].append(o)
s_groups = defaultdict(list)
for s in S.values():
    s_groups[(s["delivery_id"], s["metric"])].append(s)
l_groups = defaultdict(list)
for l in L.values():
    l_groups[(l["ad_id"], l["scope_id"])].append(l)

R = defaultdict(Counter)
notes = []
for row in d["sample_output"]:
    c = row["case_id"]
    rq = req[c]
    a, dl = rq["as_of"], rq["decision_deadline"]
    for e in json.loads(row["evidence_refs_json"]):
        sid = e["source_id"]
        pre = sid.rsplit("_", 1)[0]
        R["source_exists"][(pre, sid in lookup.get(pre, {}))] += 1
        if pre == "outcome-report" and sid in O:
            o = O[sid]
            g = [x for x in o_groups[(o["delivery_id"], o["event"])]]
            vis = [x for x in g if x["reported_on"] <= a]
            latest = max(vis, key=lambda x: x["reported_on"]) if vis else None
            R["outcome_cited_is"][("latest<=as_of" if latest and latest["report_id"] == sid else
                                   "reported>as_of" if o["reported_on"] > a else "older snapshot")] += 1
            R["outcome_cited_stage"][o["stage"]] += 1
            if len(g) > 1:
                R["outcome_cited_in_multi_group"][latest and latest["report_id"] == sid] += 1
        if pre == "secondary-report" and sid in S:
            s = S[sid]
            g = s_groups[(s["delivery_id"], s["metric"])]
            vis = [x for x in g if x["reported_on"] <= a]
            latest = max(vis, key=lambda x: x["reported_on"]) if vis else None
            R["secondary_cited_is"][("latest<=as_of" if latest and latest["report_id"] == sid else
                                     "reported>as_of" if s["reported_on"] > a else "older snapshot")] += 1
            R["secondary_cited_pending"][s["numerator"] is None] += 1
            R["secondary_cited_metric_matches_request"][s["metric"] == rq["secondary_metric"]] += 1
        if pre == "ad-limit" and sid in L:
            l = L[sid]
            g = l_groups[(l["ad_id"], l["scope_id"])]
            R["adlimit_cited_dates"][(f"eff {'<=' if l['effective_on'] <= a else '>'}as_of",
                                      f"rep {'<=' if l['reported_on'] <= a else '>'}as_of", f"versions={len(g)}")] += 1
            if len(g) > 1:
                for x in sorted(g, key=lambda r: (r["effective_on"], r["reported_on"])):
                    notes.append(f"{c} as_of={a} dl={dl} {'*' if x['limit_id']==sid else ' '}{x['limit_id']} "
                                 f"eff={x['effective_on']} rep={x['reported_on']} max=${x['max_spend_usd']} rc={x['remaining_capacity']}")
    # decision metrics reproduce from delivery spend + latest outcome count?
    for m in json.loads(row["decision_metrics_json"]):
        ad, sc = m["ad_variant_id"], m["scope"]["scope_id"]
        ds = [x for x in dels.values() if x["ad_id"] == ad and x["scope_id"] == sc]
        R["deliveries_per_metric_row"][len(ds)] += 1
        spend = sum(x["spend_usd"] for x in ds)
        if "spend_usd" in m:
            R["spend_reproduces"][abs(spend - m["spend_usd"]) < 0.01] += 1
        if "qualifying_outcomes" in m:
            tot = 0
            for x in ds:
                vis = [o for o in o_groups[(x["delivery_id"], rq["success_event"])] if o["reported_on"] <= a]
                if vis:
                    tot += max(vis, key=lambda o: o["reported_on"])["count"] or 0
            R["outcomes_reproduce(latest<=as_of, summed)"][tot == m["qualifying_outcomes"]] += 1
    # allocations: eligible + within scope cap
    for al in json.loads(row["allocations_json"]):
        s = scopes[al["scope"]["scope_id"]]
        R["alloc_scope_case_eligible"][(s["case_id"] == c, s["eligible"])] += 1
        R["alloc_le_scope_cap"][s["max_spend_usd"] is None or al["allocation_usd"] <= s["max_spend_usd"]] += 1

out = {k: {str(kk): vv for kk, vv in v.items()} for k, v in R.items()}
out["adlimit_version_examples"] = notes
(OUT / "sample_validation.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for k, v in out.items():
    if k != "adlimit_version_examples":
        print(f"{k}: {v}")
print("ad-limit version groups cited in samples (* = cited):")
for n in notes[:30]:
    print("  ", n)
