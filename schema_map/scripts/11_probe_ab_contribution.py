"""Step 11: (a) does ab-test_N belong to case_N? (b) cross-scope arm eligibility
(c) where is the 'signed contribution' value for incentive cases? Writes schema_map/out/probe_ab_contribution.json."""
import json, re
from collections import Counter, defaultdict
from common import load_all, OUT

d = load_all()
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
case_of_del = {k: scopes[v["scope_id"]]["case_id"] for k, v in dels.items()}
R = {}

# (a) ab-test number vs owning case number
by = defaultdict(list)
for t in d["ab_tests"]:
    by[t["comparison_id"]].append(t)
res = Counter()
mism = []
for cid, rows in by.items():
    cases = {case_of_del[t["delivery_id"]] for t in rows}
    n = cid.split("_")[1]
    ok = cases == {f"case_{n}"} or cases == {f"case_{int(n):02d}"} or cases == {f"case_{int(n)}"}
    res[ok] += 1
    if not ok:
        mism.append((cid, sorted(cases)))
R["abtest_number_equals_case_number"] = dict(res)
R["abtest_number_mismatches"] = mism
print("(a) ab-test_N owned by case_N:", dict(res), "mismatches:", mism[:6])
cases_with_ab = Counter(case_of_del[t["delivery_id"]] for t in d["ab_tests"])
print("    cases having any A/B test:", len(set(cases_with_ab)), "| tests per case:",
      Counter(Counter({c: 0 for c in []}) or Counter(len({t['comparison_id'] for t in d['ab_tests'] if case_of_del[t['delivery_id']] == c}) for c in set(cases_with_ab))))
q_ab = sum(1 for r in d["all_requests"] if re.search(r"\b(test|comparison|experiment|A/B)\b", r["question"], re.I))
print("    requests whose question mentions test/comparison/experiment:", q_ab)

# (b) cross-scope arms
print("(b) cross-scope A/B arms:")
R["cross_scope"] = []
for cid, rows in by.items():
    sc = sorted({dels[t["delivery_id"]]["scope_id"] for t in rows})
    if len(sc) > 1:
        info = [(t["arm_id"], dels[t["delivery_id"]]["scope_id"], scopes[dels[t["delivery_id"]]["scope_id"]]["eligible"],
                 scopes[dels[t["delivery_id"]]["scope_id"]]["audience"][:35]) for t in rows]
        R["cross_scope"].append(dict(cmp=cid, arms=info))
        print("   ", cid, info)

# (c) 'contribution' search over every text column, for incentive cases
inc_cases = {r["case_id"] for r in d["all_requests"] if r["incentive_cost_usd"]}
hits = Counter()
examples = []
for t in ["ads", "ad_limits", "case_scopes", "outcome_reports", "secondary_reports", "ab_tests"]:
    for row in d[t]:
        for k, v in row.items():
            if isinstance(v, str) and re.search(r"contribution", v, re.I):
                hits[(t, k)] += 1
                if len(examples) < 4:
                    examples.append(f"{t}.{k}: {v[:120]}")
print("(c) 'contribution' found in:", dict(hits))
for e in examples:
    print("    ", e)
r = req["case_59"]
print("    case_59 question:", r["question"][:420])
print("    case_59 objective/value/incentive:", r["objective"], repr(r["outcome_value_usd"]), r["incentive_cost_usd"])
R["contribution_hits"] = {f"{a}.{b}": v for (a, b), v in hits.items()}
(OUT / "probe_ab_contribution.json").write_text(json.dumps(R, indent=1, default=str), encoding="utf-8")
