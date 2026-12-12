"""What do the worked samples fund? Status of primary/secondary for funded vs unfunded pairs,
evidence source_id kinds, unallocated behaviour. Read-only, < 100 lines of output."""
import json, re
from collections import Counter
from common import load_csv

out = load_csv("sample_output")
req = {r["case_id"]: r for r in load_csv("sample_requests")}
funded_sec, unfunded_sec, funded_pri, unfunded_pri = Counter(), Counter(), Counter(), Counter()
ref_kinds, n_alloc, zero_alloc_cases, full_spend, partial = Counter(), 0, [], 0, []
for o in out:
    allocs = json.loads(o["allocations_json"])
    n_alloc += len(allocs)
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in allocs}
    budget = float(req[o["case_id"]]["budget_usd"])
    spent = sum(float(a["allocation_usd"]) for a in allocs)
    if not allocs:
        zero_alloc_cases.append(o["case_id"])
    elif abs(budget - spent) < 0.01:
        full_spend += 1
    else:
        partial.append((o["case_id"], budget, spent, o["unallocated_budget_usd"]))
    for m in json.loads(o["decision_metrics_json"]):
        key = (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id"))
        sec, pri = m.get("secondary") or {}, m.get("primary") or {}
        s = f"{sec.get('status')}/meets={sec.get('meets_limit')}"
        p = f"{pri.get('status')}"
        (funded_sec if key in funded else unfunded_sec)[s] += 1
        (funded_pri if key in funded else unfunded_pri)[p] += 1
    for e in json.loads(o["evidence_refs_json"]):
        sid = str(e.get("source_id"))
        m = re.match(r"([a-z][a-z\-]*)_\d+", sid)
        ref_kinds[m.group(1) if m else ("path" if "/" in sid else sid[:25])] += 1

print(f"sample cases {len(out)}, allocations {n_alloc}")
print(f"cases with no allocation: {len(zero_alloc_cases)} {zero_alloc_cases[:8]}")
print(f"cases spending the full budget: {full_spend}; partial: {len(partial)}")
for p in partial[:8]:
    print("   partial:", p)
print("\nFUNDED pairs   secondary:", dict(funded_sec))
print("UNFUNDED pairs secondary:", dict(unfunded_sec))
print("FUNDED pairs   primary  :", dict(funded_pri))
print("UNFUNDED pairs primary  :", dict(unfunded_pri))
print("\nevidence source_id kinds:", dict(ref_kinds.most_common()))
