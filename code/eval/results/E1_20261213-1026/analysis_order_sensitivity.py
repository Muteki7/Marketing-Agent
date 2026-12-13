"""E1 sensitivity: how many of the 37 references actually constrain the rank order?
Fill-to-room with (a) the R1 order, (b) the reversed order, (c) 200 random orders (seed 13)."""
import json
import random
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "code"))

from db import build_case_file  # noqa: E402
from eval.offline import allocation_rules as ar  # noqa: E402
from eval.rundata import references  # noqa: E402
from eval.sets import resolve  # noqa: E402

refs = references()
rng = random.Random(13)
ids = resolve("samples")
reverse_bad, order_sensitive, budget_binds = [], [], []
for cid in ids:
    cf = build_case_file(cid)
    want = {(a.ad_variant_id, a.scope.scope_id): round(float(a.allocation_usd), 2) for a in refs[cid].allocations}
    order = ar.ranked(cf, "per_dollar")
    if ar.fill(cf, list(reversed(order))) != want:
        reverse_bad.append(cid)
    outs = set()
    for _ in range(200):
        o = order[:]
        rng.shuffle(o)
        outs.add(json.dumps(sorted((f"{a}@{s}", v) for (a, s), v in ar.fill(cf, o).items())))
    if len(outs) > 1:
        order_sensitive.append(cid)
    spent = sum(want.values())
    if abs(spent - cf.request.budget_usd) < 1e-6 and spent > 0:
        budget_binds.append(cid)
print(json.dumps({"reverse_order_mismatch": reverse_bad, "n_reverse_mismatch": len(reverse_bad),
                  "order_sensitive_cases": order_sensitive, "n_order_sensitive": len(order_sensitive),
                  "full_budget_cases": budget_binds}, indent=1))
