"""Step 7: report tables — snapshots, pending pattern, event/metric definition matches, date filters.
Writes schema_map/out/reports.json. Prints < 100 lines."""
import json
from collections import Counter, defaultdict
from common import load_all, OUT

d = load_all()
R = {}
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
case_of_del = {k: scopes[v["scope_id"]]["case_id"] for k, v in dels.items()}

O, S = d["outcome_reports"], d["secondary_reports"]

# Pending pattern
R["outcome_pending_pattern"] = {str(k): v for k, v in Counter((o["count"] is None, o["settles_on"] is not None) for o in O).items()}
R["secondary_pending_pattern"] = {str(k): v for k, v in Counter((s["numerator"] is None, s["settles_on"] is not None) for s in S).items()}
print("Pending pattern (count is null, settles_on set):", R["outcome_pending_pattern"])
print("Pending pattern secondary (numerator null, settles_on set):", R["secondary_pending_pattern"])
print("settles_on > reported_on (outcome):", Counter(o["settles_on"] > o["reported_on"] for o in O if o["settles_on"]),
      "| secondary:", Counter(s["settles_on"] > s["reported_on"] for s in S if s["settles_on"]))
print("secondary measured zero (numerator==0):", sum(1 for s in S if s["numerator"] == 0),
      "| denominator==0:", sum(1 for s in S if s["denominator"] == 0))

# Outcome rows per delivery and snapshots per (delivery,event)
per_del = Counter(o["delivery_id"] for o in O)
per_de = Counter((o["delivery_id"], o["event"]) for o in O)
R["outcome_rows_per_delivery"] = sorted(Counter(per_del.values()).items())
R["outcome_rows_per_delivery_event"] = sorted(Counter(per_de.values()).items())
print("outcome rows/delivery:", R["outcome_rows_per_delivery"], "| rows/(delivery,event):", R["outcome_rows_per_delivery_event"])
# Do multi-row (delivery,event) groups differ by reported_on and definition?
multi = [k for k, v in per_de.items() if v > 1]
grp = defaultdict(list)
for o in O:
    if (o["delivery_id"], o["event"]) in set(multi[:2000]):
        grp[(o["delivery_id"], o["event"])].append(o)
same_date = sum(1 for g in grp.values() if len(set(x["reported_on"] for x in g)) < len(g))
print("multi-row (delivery,event) groups:", len(multi), "| groups with duplicate reported_on:", same_date)
ex = next(iter(grp.values()))
for x in sorted(ex, key=lambda r: r["reported_on"]):
    print(f"   eg {x['report_id']} {x['delivery_id']} {x['event']} stage={x['stage']} count={x['count']} "
          f"rep={x['reported_on']} settles={x['settles_on']} def={(x['measurement_definition'] or '')[:60]}")

# Event vs request success_event, for client deliveries
ev = Counter()
case_has = defaultdict(set)
for o in O:
    c = case_of_del[o["delivery_id"]]
    if not c:
        ev["peer"] += 1
        continue
    match = o["event"] == req[c]["success_event"]
    ev[(o["stage"], "event==success_event" if match else "other event")] += 1
    if match:
        case_has[c].add(o["delivery_id"])
R["event_vs_success_event"] = {str(k): v for k, v in ev.items()}
print("outcome (stage, event match):", R["event_vs_success_event"])
# Which events appear as 'other' for outcome stage? (lookalike metrics)
other_out = Counter(o["event"] for o in O if case_of_del[o["delivery_id"]] and o["stage"] == "outcome"
                    and o["event"] != req[case_of_del[o["delivery_id"]]]["success_event"])
print("outcome-stage events that are NOT the request's success_event (top 8):", other_out.most_common(8))
R["outcome_stage_other_events_top"] = other_out.most_common(20)
# Coverage: each client delivery has >=1 row with success_event?
cov = Counter(x in case_has[case_of_del[x]] for x in dels if case_of_del[x])
print("client deliveries with a success_event row:", dict(cov))
R["deliveries_with_success_event_row"] = dict(cov)

# Secondary metric vs request
sm = Counter()
for s in S:
    c = case_of_del[s["delivery_id"]]
    sm["peer" if not c else ("metric==secondary_metric" if s["metric"] == req[c]["secondary_metric"] else "other metric")] += 1
R["metric_vs_secondary_metric"] = dict(sm)
print("secondary metric match:", dict(sm))
oth = Counter((s["metric"], req[case_of_del[s["delivery_id"]]]["secondary_metric"]) for s in S
              if case_of_del[s["delivery_id"]] and s["metric"] != req[case_of_del[s["delivery_id"]]]["secondary_metric"])
print("  mismatched (report metric, request metric) top 5:", oth.most_common(5))
R["metric_mismatch_top"] = [[list(k), v] for k, v in oth.most_common(20)]
per_dm = Counter((s["delivery_id"], s["metric"]) for s in S)
print("secondary rows/(delivery,metric):", sorted(Counter(per_dm.values()).items()))

# Date filters relative to the request's as_of
def rel(date, c):
    a, dl = req[c]["as_of"], req[c]["decision_deadline"]
    return "<=as_of" if date <= a else ("as_of<..<=deadline" if date <= dl else ">deadline")

R["outcome_reported_vs_asof"] = dict(Counter(rel(o["reported_on"], case_of_del[o["delivery_id"]]) for o in O if case_of_del[o["delivery_id"]]))
R["outcome_settles_vs_asof"] = dict(Counter(rel(o["settles_on"], case_of_del[o["delivery_id"]]) for o in O if case_of_del[o["delivery_id"]] and o["settles_on"]))
R["secondary_reported_vs_asof"] = dict(Counter(rel(s["reported_on"], case_of_del[s["delivery_id"]]) for s in S if case_of_del[s["delivery_id"]]))
R["secondary_settles_vs_asof"] = dict(Counter(rel(s["settles_on"], case_of_del[s["delivery_id"]]) for s in S if case_of_del[s["delivery_id"]] and s["settles_on"]))
R["delivery_date_vs_asof"] = dict(Counter(rel(x["delivery_date"], case_of_del[k]) for k, x in dels.items() if case_of_del[k]))
R["ab_reported_vs_asof"] = dict(Counter(rel(t["reported_on"], case_of_del[t["delivery_id"]]) for t in d["ab_tests"]))
R["ad_limit_effective_vs_asof"] = dict(Counter(rel(l["effective_on"], scopes[l["scope_id"]]["case_id"]) for l in d["ad_limits"]))
R["ad_limit_reported_vs_asof"] = dict(Counter(rel(l["reported_on"], scopes[l["scope_id"]]["case_id"]) for l in d["ad_limits"]))
R["video_reported_vs_asof"] = dict(Counter(rel(v["reported_on"], case_of_del[v["delivery_id"]]) for v in d["video_segment_metrics"] if case_of_del[v["delivery_id"]]))
for k in [k for k in R if k.endswith("_vs_asof")]:
    print(f"{k}: {R[k]}")

(OUT / "reports.json").write_text(json.dumps(R, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
