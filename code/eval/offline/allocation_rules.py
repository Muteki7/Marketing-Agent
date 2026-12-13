"""E1: candidate allocation rules as plain functions over the case file, scored against the references.

  python code/eval/offline/allocation_rules.py --cases dev25            # choose on dev25
  python code/eval/offline/allocation_rules.py --cases holdout12        # confirm the chosen rule
  python code/eval/offline/allocation_rules.py --cases samples --json   # all 37, per case

Rules (eval_plan.md §6, E1):
  R1  rank proven pairs (P3) by the objective and fill each in rank order to its room (P4)
  R2  only the single best proven pair per scope, filled to its room
  R3  R1, but skip a pair worse than its scope's best by more than X (fraction)
net_value ranking is a parameter: absolute net value, or net value per dollar of past spend (Schema.md §5.6
says the samples rank per dollar). The script reports, but does not decide: if one rule reproduces all 37
reference allocations exactly, eval_plan E1 says stop and ask the user (it would revisit D5).
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path
from typing import Callable

CODE = Path(__file__).resolve().parents[2]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from db import build_case_file  # noqa: E402
from eval.rundata import references  # noqa: E402
from eval.score_t1 import amount_err, pair_f1, unalloc_err  # noqa: E402
from eval.sets import resolve  # noqa: E402
from schema import Allocation, CaseFile, Candidate, FinalPlan, ScopeRef  # noqa: E402

Pair = tuple[str, str]


def score_key(c: Candidate, objective: str, net_mode: str) -> float:
    """Lower sorts first (better)."""
    v = float(c.primary.value)
    if objective == "cost_per_outcome":
        return v
    if objective == "net_value":
        return -(v / c.spend_usd) if net_mode == "per_dollar" and c.spend_usd else -v
    return -v                                           # max_confirmed_outcomes


def ranked(cf: CaseFile, net_mode: str) -> list[Candidate]:
    obj = cf.request.objective
    return sorted([c for c in cf.candidates if c.proven and not c.blocks],
                  key=lambda c: (score_key(c, obj, net_mode), c.scope_id, c.ad_id))


def fill(cf: CaseFile, ordered: list[Candidate]) -> dict[Pair, float]:
    budget = cf.request.budget_usd
    scope_left = {s.scope_id: s.room_usd for s in cf.scopes}
    out: dict[Pair, float] = {}
    for c in ordered:
        caps = [budget]
        if c.ad_limit and c.ad_limit.max_spend_usd is not None:
            caps.append(c.ad_limit.max_spend_usd)
        if scope_left.get(c.scope_id) is not None:
            caps.append(scope_left[c.scope_id])
        amt = max(0.0, min(caps))
        if c.ad_limit and "indivisible" in c.ad_limit.flags and amt < (c.ad_limit.max_spend_usd or 0):
            continue
        if amt <= 0:
            continue
        out[(c.ad_id, c.scope_id)] = round(amt, 2)
        budget -= amt
        if scope_left.get(c.scope_id) is not None:
            scope_left[c.scope_id] -= amt
    return out


def r1(cf: CaseFile, net_mode: str = "per_dollar") -> dict[Pair, float]:
    return fill(cf, ranked(cf, net_mode))


def r2(cf: CaseFile, net_mode: str = "per_dollar") -> dict[Pair, float]:
    seen, best = set(), []
    for c in ranked(cf, net_mode):
        if c.scope_id not in seen:
            seen.add(c.scope_id)
            best.append(c)
    return fill(cf, best)


def r3(cf: CaseFile, x: float, net_mode: str = "per_dollar") -> dict[Pair, float]:
    obj = cf.request.objective
    order = ranked(cf, net_mode)
    best: dict[str, float] = {}
    for c in order:
        best.setdefault(c.scope_id, score_key(c, obj, net_mode))
    keep = []
    for c in order:
        k, b = score_key(c, obj, net_mode), best[c.scope_id]
        # keys are "lower is better"; allow k within x of b, measured on the magnitude of the best value
        if k <= b + abs(b) * x:
            keep.append(c)
    return fill(cf, keep)


def production(cf: CaseFile) -> dict[Pair, float]:
    """The shipped rule (policy.allocate, D13), without an interpretation (no S2 hard stops or stated values)."""
    from db import build_context
    from policy import allocate
    return allocate(build_context(cf)).amounts()


def rules(xs: list[float]) -> dict[str, Callable[[CaseFile], dict[Pair, float]]]:
    out: dict[str, Callable] = {"R1[production]": production}
    for mode in ("per_dollar", "absolute"):
        out[f"R1[{mode}]"] = lambda cf, m=mode: r1(cf, m)
        out[f"R2[{mode}]"] = lambda cf, m=mode: r2(cf, m)
        for x in xs:
            out[f"R3[x={x:g},{mode}]"] = lambda cf, m=mode, x=x: r3(cf, x, m)
    return out


def as_plan(cf: CaseFile, allocs: dict[Pair, float]) -> FinalPlan:
    return FinalPlan(allocations=[Allocation(ad_variant_id=a, scope=ScopeRef(scope_id=s), allocation_usd=v)
                                  for (a, s), v in allocs.items()],
                     unallocated_budget_usd=round(cf.request.budget_usd - sum(allocs.values()), 2),
                     decision_metrics=[], creative_recommendations=[], comparisons=[], evidence_refs=[], rationale="")


def evaluate(rule: Callable[[CaseFile], dict[Pair, float]], case_ids: list[str]) -> dict:
    refs = references()
    per = {}
    for cid in case_ids:
        cf = build_case_file(cid)
        gen, ref = as_plan(cf, rule(cf)), refs[cid]
        b = cf.request.budget_usd
        exact = {k: round(v, 2) for k, v in rule(cf).items()} == \
                {(a.ad_variant_id, a.scope.scope_id): round(float(a.allocation_usd), 2) for a in ref.allocations}
        per[cid] = {"pair_f1": pair_f1(gen, ref), "amount_err": amount_err(gen, ref, b),
                    "unalloc_err": unalloc_err(gen, ref, b), "exact": exact}
    mean = lambda k: round(statistics.fmean(v[k] for v in per.values()), 4)  # noqa: E731
    return {"pair_f1": mean("pair_f1"), "amount_err": mean("amount_err"), "unalloc_err": mean("unalloc_err"),
            "exact": sum(v["exact"] for v in per.values()), "cases": len(per), "per_case": per}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", default="dev25", help="dev25 | holdout12 | samples | comma-separated IDs")
    ap.add_argument("--x", default="0.1,0.25,0.5", help="R3 thresholds (fractions)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    ids = resolve(a.cases)
    xs = [float(v) for v in a.x.split(",") if v]
    results = {name: evaluate(fn, ids) for name, fn in rules(xs).items()}
    # §4.3 order among allocation metrics: pair_f1 (higher), then amount_err (lower)
    order = sorted(results, key=lambda n: (-results[n]["pair_f1"], results[n]["amount_err"], n))
    if a.json:
        print(json.dumps({n: results[n] for n in order}, indent=1))
        return
    print(f"cases: {a.cases} ({len(ids)})")
    print(f"{'rule':<26} {'pair_f1':>8} {'amount_err':>10} {'unalloc_err':>11} {'exact':>7}")
    for n in order:
        r = results[n]
        print(f"{n:<26} {r['pair_f1']:>8.4f} {r['amount_err']:>10.4f} {r['unalloc_err']:>11.4f} "
              f"{r['exact']:>3}/{r['cases']}")
    full = [n for n in order if results[n]["exact"] == results[n]["cases"]]
    if full and len(ids) == 37:
        print(f"\nNOTE: {full} reproduce all 37 reference allocations exactly. Per eval_plan E1: stop and ask the "
              "user whether to move allocation into code (revisits D5).")


if __name__ == "__main__":
    main()
