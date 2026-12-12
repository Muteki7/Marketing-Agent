"""Profile the 37 worked samples to pick a stratified dev set and a held-out set. Read-only, < 100 lines."""
import json
from collections import Counter
from common import load_csv, load_table

req = {r["case_id"]: r for r in load_csv("sample_requests")}
out = {o["case_id"]: o for o in load_csv("sample_output")}
scopes = load_table("case_scopes")
n_scopes = Counter(s["case_id"] for s in scopes)
n_elig = Counter(s["case_id"] for s in scopes if s["eligible"] == 1)
zero_cap = Counter(s["case_id"] for s in scopes if s["eligible"] == 1 and s["max_spend_usd"] == 0)

print("case     objective            op  inc  val  sc/el zc  alloc  spend  cmp(a/p) vid  crea refs")
tags_all = Counter()
for cid in sorted(req, key=lambda c: int(c.split("_")[1])):
    r, o = req[cid], out[cid]
    allocs = json.loads(o["allocations_json"])
    comps = json.loads(o["comparisons_json"])
    refs = json.loads(o["evidence_refs_json"])
    crea = json.loads(o["creative_recommendations_json"])
    a = sum(1 for c in comps if c.get("status") == "analyzed")
    p = sum(1 for c in comps if c.get("status") == "proposed")
    vid = sum(1 for e in refs if str(e.get("source_id", "")).startswith("video-segment"))
    budget = float(r["budget_usd"]); spent = sum(float(x["allocation_usd"]) for x in allocs)
    sp = "none" if not allocs else ("full" if abs(budget - spent) < .01 else "part")
    feas = any(k in c for c in comps for k in ("estimated_cost_usd", "fits_budget", "fits_deadline"))
    tags = [r["objective"][:20], r["secondary_operator"], "inc" if r["incentive_cost_usd"] else "",
            "val" if r["outcome_value_usd"] else "", sp, "ab" if a else "", "prop" if p else "",
            "vid" if vid else "", "feas" if feas else "", "zc" if zero_cap[cid] else ""]
    tags_all.update(t for t in tags if t)
    print(f"{cid:<8} {r['objective'][:20]:<20} {r['secondary_operator']:<3} {('y' if r['incentive_cost_usd'] else '-'):<4} "
          f"{('y' if r['outcome_value_usd'] else '-'):<4} {n_scopes[cid]}/{n_elig[cid]:<3} {zero_cap[cid]:<3} "
          f"{len(allocs):<6} {sp:<6} {a}/{p}{' F' if feas else '  '}    {vid:<4} {len(crea):<4} {len(refs)}")
print("\ntag counts:", dict(tags_all.most_common()))
print("scored objectives:", dict(Counter(r["objective"] for r in load_csv("requests")).most_common()))
