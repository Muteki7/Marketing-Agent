"""E2: P6 tolerance and rounding rule, offline.

  python code/eval/offline/tolerance.py

Reports, for each tolerance, how many of the 37 reference plans gate G3 accepts (decision-metric values only
vary with the tolerance), the smallest tolerance that accepts 37/37, and which 2-decimal rounding rule
(half-up, Python round, truncation) reproduces the reference values from the unrounded pooled counts.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, Decimal
from pathlib import Path

CODE = Path(__file__).resolve().parents[2]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from db import build_case_file, build_context  # noqa: E402
from eval.rundata import references  # noqa: E402
from policy import check_plan  # noqa: E402

TOLERANCES = [0.0, 0.0001, 0.001, 0.002, 0.005, 0.006, 0.01, 0.02, 0.05]
ROUNDERS = {
    "half_up": lambda x: float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)),
    "half_even_decimal": lambda x: float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)),
    "python_round": lambda x: round(x, 2),
    "truncate": lambda x: math.trunc(x * 100) / 100,
}


def raw_values(cf) -> dict[tuple, dict]:
    """Unrounded primary and secondary values per candidate pair, from the pooled counts."""
    req = cf.request
    out = {}
    for c in cf.candidates:
        n = c.outcome.count
        prim = None
        if c.outcome.status == "confirmed" and n is not None:
            if req.objective == "cost_per_outcome":
                prim = c.spend_usd / n if n else None
            elif req.objective == "net_value" and c.value_per_outcome_usd is not None:
                prim = n * (c.value_per_outcome_usd - (req.incentive_cost_usd or 0.0)) - c.spend_usd
            elif req.objective == "max_confirmed_outcomes":
                prim = float(n)
        s = c.secondary
        sec = 100.0 * s.numerator / s.denominator if s.status == "confirmed" and s.denominator else None
        out[(c.ad_id, c.scope_id)] = {"primary": prim, "secondary": sec}
    return out


def sweep() -> dict:
    refs = references()
    ctxs = {cid: build_context(build_case_file(cid)) for cid in refs}
    by_tol = {}
    for tol in TOLERANCES:
        accepted = sum(1 for cid, ref in refs.items()
                       if not [v for v in check_plan(ref, ctxs[cid], p6_tol=tol) if v.check == "P6"])
        by_tol[str(tol)] = accepted
    smallest = next((t for t in TOLERANCES if by_tol[str(t)] == len(refs)), None)
    matches = {name: 0 for name in ROUNDERS}
    total = 0
    for cid, ref in refs.items():
        raw = raw_values(ctxs[cid].case_file)
        for m in ref.decision_metrics:
            r = raw.get((m.ad_variant_id, m.scope.scope_id))
            if not r:
                continue
            for part, refval in (("primary", m.primary.value), ("secondary", m.secondary.value)):
                if r[part] is None or refval is None:
                    continue
                total += 1
                for name, fn in ROUNDERS.items():
                    matches[name] += abs(fn(r[part]) - float(refval)) < 1e-9
    return {"cases": len(refs), "accepted_by_tolerance": by_tol, "smallest_tolerance_accepting_all": smallest,
            "rounding_matches": {k: f"{v}/{total}" for k, v in matches.items()}}


def main(argv=None):
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args(argv)
    print(json.dumps(sweep(), indent=1))


if __name__ == "__main__":
    main()
