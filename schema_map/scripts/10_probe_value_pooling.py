"""Step 10: where does the net_value unit value come from when the CSV is blank? Which cases pool deliveries?
Writes schema_map/out/probe_value_pooling.json. Prints < 100 lines."""
import json, re
from collections import Counter, defaultdict
from common import load_all, load_briefs, OUT

d = load_all()
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
ads = {a["ad_id"]: a for a in d["ads"]}
case_of_del = {k: scopes[v["scope_id"]]["case_id"] for k, v in dels.items()}
briefs = {b["labelled_ids"][0]: b for b in load_briefs()}
R = {}

miss = [r for r in d["all_requests"] if r["objective"] == "net_value" and not r["outcome_value_usd"]]
R["missing_value_cases"] = []
print("A. net_value cases with blank outcome_value_usd:", len(miss))
for r in miss[:16]:
    money = re.findall(r"\$\s?\d[\d,.]*[^.]{0,40}", r["question"])
    b = briefs[r["campaign_id"]]["text"]
    bmoney = [m for m in re.findall(r"[^\n]{0,50}(?:USD|\$)\s?\d[\d,.]*[^\n]{0,30}", b) if "budget" not in m.lower()]
    evs = sorted(set(o["event"] for o in d["outcome_reports"] if case_of_del[o["delivery_id"]] == r["case_id"]))
    R["missing_value_cases"].append(dict(case=r["case_id"], set=r["_set"], incentive=r["incentive_cost_usd"],
                                         question_money=money, brief_money=bmoney, events=evs))
    print(f"  {r['case_id']:<9}{r['_set']:<7}inc={r['incentive_cost_usd'] or '-':<5} q$={[m[:45] for m in money][:2]}")
    print(f"           brief$={[m.strip()[:70] for m in bmoney][:2]} events={[e[:30] for e in evs][:4]}")

# Brief sections that mention value/contribution
print("B. brief lines mentioning value/contribution/margin:")
for cid, b in briefs.items():
    for line in b["text"].splitlines():
        if re.search(r"contribution|margin|unit value|order value", line, re.I):
            print(f"   {cid} {b['file']}: {line.strip()[:120]}")

# Pooling cases
pairs = defaultdict(list)
for x in dels.values():
    pairs[(x["ad_id"], x["scope_id"])].append(x)
pooled = {k: v for k, v in pairs.items() if len(v) > 1}
R["pooled_pairs"] = []
print("C. (ad,scope) pairs with 2+ deliveries:")
for k, v in pooled.items():
    s = scopes[k[1]]
    c = s["case_id"]
    in_ab = [t["comparison_id"] for t in d["ab_tests"] if t["delivery_id"] in {x["delivery_id"] for x in v}]
    R["pooled_pairs"].append(dict(ad=k[0], scope=k[1], case=c, deliveries=[x["delivery_id"] for x in v], ab=in_ab))
    print(f"   {k} case={c} src={ads[k[0]]['ad_source']} elig={s['eligible']} dates={[x['delivery_date'] for x in v]}"
          f" as_of={req[c]['as_of'] if c else '-'} ab={sorted(set(in_ab))}")

# 3-delivery A/B comparisons: which arm pools 2 deliveries, same ad+scope?
by = defaultdict(list)
for t in d["ab_tests"]:
    by[t["comparison_id"]].append(t)
print("D. A/B comparisons where an arm has 2 deliveries:")
R["ab_pooled_arms"] = []
for cmp_id, rows in by.items():
    arms = Counter(t["arm_id"] for t in rows)
    for arm, n in arms.items():
        if n > 1:
            ds = [dels[t["delivery_id"]] for t in rows if t["arm_id"] == arm]
            same = len(set((x["ad_id"], x["scope_id"]) for x in ds)) == 1
            R["ab_pooled_arms"].append(dict(cmp=cmp_id, arm=arm, same_ad_scope=same,
                                            case=case_of_del[ds[0]["delivery_id"]]))
print("   ", Counter((x["same_ad_scope"]) for x in R["ab_pooled_arms"]), "examples:", R["ab_pooled_arms"][:3])
cross = [c for c, rows in by.items() if len(set(dels[t["delivery_id"]]["scope_id"] for t in rows)) > 1]
for c in cross:
    rows = by[c]
    print(f"   cross-scope {c}: " + "; ".join(f"{t['arm_id']}:{dels[t['delivery_id']]['ad_id']}@{scopes[dels[t['delivery_id']]['scope_id']]['region']}"
                                              for t in rows))

(OUT / "probe_value_pooling.json").write_text(json.dumps(R, indent=1, default=str), encoding="utf-8")
