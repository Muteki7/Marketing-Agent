"""E5 finding 2: how often R1's greedy per-dollar fill loses to a better choice of indivisible blocks.
No model calls. Run from the repository root:

  python code/eval/results/E5_20261213-1548/analysis_block_choice.py

For each case (500 scored and the 37 labelled samples) it builds the case file and context (no S2, so no
interpretation hard stops), runs policy.allocate() (R1), then replays R1's own fill rule
(min(budget left, ad-limit, scope room left); skip an indivisible block that can't be funded in full) over
every order of the ranked pairs (only when there are at most 7) and keeps the order with the largest projected
total = sum(amount x value_per_dollar). A case counts as "R1 suboptimal" when that best total beats R1's by
more than 1e-6. For the labelled samples it also reports whether the best order still matches the reference.
"""
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))

import db as dbmod  # noqa: E402
from eval.rundata import references  # noqa: E402
from eval.sets import LABELLED, resolve  # noqa: E402
from policy import MONEY_TOLERANCE, _hard_stop_pairs, allocate, value_per_dollar  # noqa: E402

ONE_BOOKING = re.compile(r"at most one|one (complete )?(signed )?(booking|block)|only one|single (booking|block)",
                         re.I)


def fill(order, ctx):
    cf, req = ctx.case_file, ctx.case_file.request
    budget, scope_left, out = req.budget_usd, {s.scope_id: s.room_usd for s in cf.scopes}, {}
    for c in order:
        caps = [budget]
        if c.ad_limit and c.ad_limit.max_spend_usd is not None:
            caps.append(c.ad_limit.max_spend_usd)
        if scope_left.get(c.scope_id) is not None:
            caps.append(scope_left[c.scope_id])
        amt = max(0.0, min(caps))
        if c.ad_limit and "indivisible" in c.ad_limit.flags and amt + MONEY_TOLERANCE < (c.ad_limit.max_spend_usd or 0):
            continue
        amt = round(amt, 2)
        if amt <= 0:
            continue
        out[(c.ad_id, c.scope_id)] = amt
        budget -= amt
        if scope_left.get(c.scope_id) is not None:
            scope_left[c.scope_id] -= amt
    return out


def total(alloc, ctx):
    by = {(c.ad_id, c.scope_id): c for c in ctx.case_file.candidates}
    return sum(a * value_per_dollar(by[k], ctx.case_file.request.objective) for k, a in alloc.items())


def check(cid, db):
    cf = dbmod.build_case_file(cid, db)
    ctx = dbmod.build_context(cf, db)
    hard = _hard_stop_pairs(ctx)
    ranked = [c for c in cf.candidates if not c.blocks and c.proven
              and f"{c.ad_id}@{c.scope_id}" not in hard]
    r1 = allocate(ctx).amounts()
    n_indiv = sum(1 for c in ranked if c.ad_limit and "indivisible" in c.ad_limit.flags)
    info = {"case": cid, "objective": cf.request.objective, "ranked": len(ranked), "indivisible_ranked": n_indiv,
            "one_booking_wording": bool(ONE_BOOKING.search(cf.request.question))}
    if len(ranked) > 7:
        return {**info, "skipped": "more than 7 ranked pairs"}
    best = max((fill(p, ctx) for p in itertools.permutations(ranked)), key=lambda a: total(a, ctx), default={})
    t1, tb = total(r1, ctx), total(best, ctx)
    return {**info, "r1": {f"{a}@{s}": v for (a, s), v in r1.items()}, "r1_total": round(t1, 4),
            "best": {f"{a}@{s}": v for (a, s), v in best.items()}, "best_total": round(tb, 4),
            "r1_suboptimal": tb > t1 + 1e-6}


if __name__ == "__main__":
    db = dbmod.DB()
    refs = references()
    scored = [check(c, db) for c in resolve("scored")]
    labelled = [check(c, db) for c in sorted(LABELLED)]
    for x in labelled:
        if "best" in x:
            ref = {f"{a.ad_variant_id}@{a.scope.scope_id}": float(a.allocation_usd) for a in refs[x["case"]].allocations}
            x["best_matches_reference"] = x["best"] == ref
    sub = [x for x in scored if x.get("r1_suboptimal")]
    out = {
        "scored_cases": len(scored),
        "scored_skipped_over_7_pairs": sum(1 for x in scored if "skipped" in x),
        "scored_r1_suboptimal": len(sub),
        "scored_r1_suboptimal_by_objective": {o: sum(1 for x in sub if x["objective"] == o)
                                              for o in sorted({x["objective"] for x in sub})},
        "scored_r1_suboptimal_with_one_booking_wording": sum(1 for x in sub if x["one_booking_wording"]),
        "scored_best_funds_2plus_indivisible_under_one_booking_wording": [
            x["case"] for x in scored if "best" in x and x["one_booking_wording"] and len(x["best"]) > 1],
        "labelled_r1_suboptimal": [x["case"] for x in labelled if x.get("r1_suboptimal")],
        "labelled_best_matches_reference": sum(1 for x in labelled if x.get("best_matches_reference")),
        "labelled_checked": sum(1 for x in labelled if "best" in x),
        "scored_suboptimal_cases": sub,
    }
    print(json.dumps(out, indent=1))
