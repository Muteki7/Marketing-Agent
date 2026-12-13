"""E1 detail: which cases separate the rules, and what the net_value / multi-pair cases look like."""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "code"))

from db import build_case_file  # noqa: E402
from eval.offline import allocation_rules as ar  # noqa: E402
from eval.rundata import references  # noqa: E402
from eval.sets import resolve  # noqa: E402

ids = resolve("samples")
refs = references()
rules = ar.rules([0.1, 0.25, 0.5])
out = {"non_exact": {}, "cases": {}}
for name, fn in rules.items():
    bad = []
    for cid in ids:
        cf = build_case_file(cid)
        got = {k: round(v, 2) for k, v in fn(cf).items()}
        want = {(a.ad_variant_id, a.scope.scope_id): round(float(a.allocation_usd), 2) for a in refs[cid].allocations}
        if got != want:
            bad.append({"case": cid, "rule": {f"{a}@{s}": v for (a, s), v in got.items()},
                        "ref": {f"{a}@{s}": v for (a, s), v in want.items()}})
    out["non_exact"][name] = bad

# profile of all 37: objective, proven pairs, funded pairs, full vs partial spend, binding constraint
for cid in ids:
    cf = build_case_file(cid)
    req = cf.request
    proven = [c for c in cf.candidates if c.proven and not c.blocks]
    ref = refs[cid]
    spent = sum(float(a.allocation_usd) for a in ref.allocations)
    out["cases"][cid] = {
        "objective": req.objective, "budget": req.budget_usd, "ref_spent": round(spent, 2),
        "n_candidates": len(cf.candidates), "n_proven_unblocked": len(proven),
        "n_ref_funded": len(ref.allocations),
        "proven": [{"pair": f"{c.ad_id}@{c.scope_id}", "primary": c.primary.value, "spend": c.spend_usd,
                    "pair_cap": c.pair_cap_usd,
                    "per_dollar": (round(float(c.primary.value) / c.spend_usd, 4)
                                   if req.objective == "net_value" and c.spend_usd else None)}
                   for c in ar.ranked(cf, "per_dollar")],
    }
print(json.dumps(out, indent=1, default=str))
