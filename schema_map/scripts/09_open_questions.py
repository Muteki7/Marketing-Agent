"""Step 9: answer remaining open questions (pooling, ad-limit versions, metric gaps, value sources).
Writes schema_map/out/open_questions.json. Prints < 100 lines."""
import json, re
from collections import Counter, defaultdict
from common import load_all, load_briefs, OUT

d = load_all()
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
case_of_del = {k: scopes[v["scope_id"]]["case_id"] for k, v in dels.items()}
R = {}


def cut(s, n=110):
    s = str(s).replace("\n", " ")
    return s if len(s) <= n else s[:n] + "…"


# 1. pooling: deliveries per (ad, scope)
pairs = Counter((x["ad_id"], x["scope_id"]) for x in dels.values())
R["deliveries_per_ad_scope"] = sorted(Counter(pairs.values()).items())
print("1. deliveries per (ad,scope):", R["deliveries_per_ad_scope"])
multi = [k for k, v in pairs.items() if v > 1][:2]
for k in multi:
    ds = [x for x in dels.values() if (x["ad_id"], x["scope_id"]) == k]
    print("   eg", k, [(x["delivery_id"], x["delivery_date"], x["spend_usd"]) for x in ds])

# 2. pending outcome rows that settle <= as_of: superseded?
O = d["outcome_reports"]
grp = defaultdict(list)
for o in O:
    grp[(o["delivery_id"], o["event"])].append(o)
res = Counter()
for o in O:
    c = case_of_del[o["delivery_id"]]
    if o["count"] is None and c and o["settles_on"] <= req[c]["as_of"]:
        later = [x for x in grp[(o["delivery_id"], o["event"])] if x["reported_on"] > o["reported_on"]]
        res[("has later snapshot" if later else "no later snapshot",
             "later<=as_of" if any(x["reported_on"] <= req[c]["as_of"] for x in later) else "-")] += 1
R["pending_settled_before_asof"] = {str(k): v for k, v in res.items()}
print("2. outcome pending rows with settles_on<=as_of:", R["pending_settled_before_asof"])

# 3. request secondary_metric with no matching secondary report rows
S = d["secondary_reports"]
have = defaultdict(set)
for s in S:
    c = case_of_del[s["delivery_id"]]
    if c:
        have[c].add(s["metric"])
gap = [c for c, r in req.items() if r["secondary_metric"] not in have[c]]
R["cases_secondary_metric_absent"] = gap
print("3. cases whose secondary_metric is absent from their secondary reports:", len(gap), gap[:8])
for c in gap[:3]:
    evs = Counter(o["event"] for o in O if case_of_del[o["delivery_id"]] == c)
    print(f"   {c} wants '{req[c]['secondary_metric']}' {req[c]['secondary_operator']}{req[c]['secondary_limit_pct']}"
          f" | reports have {sorted(have[c])} | events {sorted(evs)}")
    print("     Q:", cut(req[c]["question"], 150))

# 4. client deliveries w/o success_event row
noev = [k for k in dels if case_of_del[k] and not any(o["event"] == req[case_of_del[k]]["success_event"] for o in grp_ if True) ] if False else None
by_del = defaultdict(list)
for o in O:
    by_del[o["delivery_id"]].append(o)
noev = [k for k in dels if case_of_del[k] and not any(o["event"] == req[case_of_del[k]]["success_event"] for o in by_del[k])]
R["deliveries_without_success_event"] = dict(
    n=len(noev), eligible=dict(Counter(scopes[dels[k]["scope_id"]]["eligible"] for k in noev)),
    rows_they_have=dict(Counter(len(by_del[k]) for k in noev)))
print("4. client deliveries w/o success_event row:", R["deliveries_without_success_event"])
if noev:
    k = noev[0]
    print("   eg", k, case_of_del[k], "wants", req[case_of_del[k]]["success_event"], "has",
          [(o["event"], o["stage"], o["count"]) for o in by_del[k]])

# 5. ad_limit versions vs as_of — show 3 multi-version groups
L = d["ad_limits"]
lg = defaultdict(list)
for l in L:
    lg[(l["ad_id"], l["scope_id"])].append(l)
kinds = Counter()
shown = 0
for k, g in lg.items():
    if len(g) < 2:
        continue
    c = scopes[k[1]]["case_id"]
    a = req[c]["as_of"]
    pattern = tuple(("E<=" if x["effective_on"] <= a else "E>") + ("R<=" if x["reported_on"] <= a else "R>")
                    for x in sorted(g, key=lambda r: (r["effective_on"], r["reported_on"])))
    kinds[pattern] += 1
    if shown < 2 and len(g) == 3:
        shown += 1
        print(f"5. eg {k} {c} as_of={a} deadline={req[c]['decision_deadline']}")
        for x in sorted(g, key=lambda r: (r["effective_on"], r["reported_on"])):
            print(f"     {x['limit_id']} eff={x['effective_on']} rep={x['reported_on']} max=${x['max_spend_usd']}"
                  f" rc={x['remaining_capacity']} :: {cut(x['reason'], 70)}")
R["ad_limit_version_patterns"] = {str(k): v for k, v in kinds.items()}
print("   version date patterns (E=effective,R=reported vs as_of):", dict(kinds.most_common(6)))

# 6. eligible scopes without a cap
nocap = [s for s in d["case_scopes"] if s["eligible"] == 1 and s["max_spend_usd"] is None]
lim_scopes = set(l["scope_id"] for l in L)
R["eligible_no_cap"] = dict(n=len(nocap), with_ad_limits=sum(1 for s in nocap if s["scope_id"] in lim_scopes))
print("6. eligible scopes with null max_spend:", R["eligible_no_cap"])
ineli_cap = Counter((s["eligible"], s["max_spend_usd"]) for s in d["case_scopes"] if s["eligible"] == 1 and s["max_spend_usd"] == 0)
print("   eligible scopes with max_spend == 0:", sum(ineli_cap.values()))

# 7. same region both eligible and ineligible inside a case (IKEA-style trap)
cr = defaultdict(lambda: defaultdict(set))
for s in d["case_scopes"]:
    if s["case_id"]:
        cr[s["case_id"]][s["region"]].add(s["eligible"])
mixed = [c for c, m in cr.items() if any(len(v) > 1 for v in m.values())]
R["cases_with_region_both_eligible_and_not"] = len(mixed)
print("7. cases where one region has eligible AND ineligible scopes:", len(mixed), mixed[:5])
if mixed:
    c = mixed[0]
    for s in [s for s in d["case_scopes"] if s["case_id"] == c]:
        print(f"   {s['scope_id']} {s['region']} elig={s['eligible']} cap={s['max_spend_usd']} "
              f"{s['platform']}/{s['channel']}/{s['os']}/{s['language']}/{s['age_band']} aud={cut(s['audience'],40)}")

# 8. net_value value source
nv = [r for r in d["all_requests"] if r["objective"] == "net_value"]
miss = [r for r in nv if not r["outcome_value_usd"]]
dollar = sum(1 for r in miss if re.search(r"\$\s?\d", r["question"]))
R["net_value"] = dict(total=len(nv), missing_value=len(miss), missing_with_dollar_in_question=dollar)
print("8. net_value rows:", R["net_value"])
for r in miss[:2]:
    print("   ", r["case_id"], r["_set"], "Q:", cut(r["question"], 160))
inc = [r for r in d["all_requests"] if r["incentive_cost_usd"]]
print("   incentive rows:", len(inc), Counter(r["objective"] for r in inc))
for r in inc[:1]:
    print("   ", r["case_id"], "incentive", r["incentive_cost_usd"], "value", r["outcome_value_usd"], "Q:", cut(r["question"], 140))
briefs = load_briefs()
print("   briefs mentioning a unit/order value:", sum(1 for b in briefs if re.search(r"value|contribution|margin", b["text"], re.I)))

# 9. id parity vs stage (my earlier guess)
par = Counter((int(o["report_id"].rsplit("_", 1)[1]) % 2, o["stage"]) for o in O)
R["outcome_id_parity_vs_stage"] = {str(k): v for k, v in par.items()}
print("9. outcome report id parity x stage:", R["outcome_id_parity_vs_stage"])

(OUT / "open_questions.json").write_text(json.dumps(R, indent=1, default=str), encoding="utf-8")
