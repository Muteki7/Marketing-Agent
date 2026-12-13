"""T1 scoring (eval_plan.md §4). No model calls.

  python code/eval/score_t1.py --run <run_id> [--json]     score one run (reference metrics where labelled)
  python code/eval/score_t1.py --self-test                 the 37 reference plans scored against themselves

§4.1 against the reference: pair_f1, amount_err, unalloc_err, metric_agree, evidence_recall, evidence_precision,
     comparison_agree, creative_count_delta.
§4.2 invariants (every set): violations_first_submit, outcome_label, harness_errors, cli_parse_failures,
     value_source_ok, cost (model calls, S3 turns, tool calls, seconds; tokens for backend=api only).
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from db import build_case_file  # noqa: E402
from eval.rundata import RunData, load_run, references  # noqa: E402
from eval.sets import LABELLED  # noqa: E402
from policy import P6_TOLERANCE  # noqa: E402
from schema import FinalPlan  # noqa: E402

REFERENCE_METRICS = ["pair_f1", "amount_err", "unalloc_err", "metric_agree", "evidence_recall", "evidence_precision",
                     "comparison_agree", "creative_count_delta"]
INVARIANT_METRICS = ["violations_first_submit", "harness_errors", "cli_parse_failures", "model_calls", "s3_turns",
                     "tool_calls", "seconds", "input_tokens", "output_tokens"]
HARNESS_FALLBACK = ("harness error", "backend error", "model call failed")


# ------------------------------------------------------------------------------------------------
# §4.1 against the reference
# ------------------------------------------------------------------------------------------------

def _amounts(p: FinalPlan) -> dict[tuple, float]:
    out: dict[tuple, float] = {}
    for a in p.allocations:
        k = (a.ad_variant_id, a.scope.scope_id)
        out[k] = out.get(k, 0.0) + float(a.allocation_usd)
    return out


def pair_f1(gen: FinalPlan, ref: FinalPlan) -> float:
    g, r = set(_amounts(gen)), set(_amounts(ref))
    if not g and not r:
        return 1.0
    tp = len(g & r)
    if tp == 0:
        return 0.0
    prec, rec = tp / len(g), tp / len(r)
    return 2 * prec * rec / (prec + rec)


def amount_err(gen: FinalPlan, ref: FinalPlan, budget: float) -> float:
    g, r = _amounts(gen), _amounts(ref)
    return sum(abs(g.get(k, 0.0) - r.get(k, 0.0)) for k in set(g) | set(r)) / budget if budget else 0.0


def unalloc_err(gen: FinalPlan, ref: FinalPlan, budget: float) -> float:
    return abs(float(gen.unallocated_budget_usd) - float(ref.unallocated_budget_usd)) / budget if budget else 0.0


def _close(a, b, tol) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol + 1e-9


def metric_agree(gen: FinalPlan, ref: FinalPlan, tol: float = P6_TOLERANCE) -> float | None:
    rows = {(m.ad_variant_id, m.scope.scope_id): m for m in gen.decision_metrics}
    if not ref.decision_metrics:
        return None
    ok = 0
    for m in ref.decision_metrics:
        g = rows.get((m.ad_variant_id, m.scope.scope_id))
        ok += bool(g and _close(g.primary.value, m.primary.value, tol) and g.primary.status == m.primary.status
                   and _close(g.secondary.value, m.secondary.value, tol) and g.secondary.status == m.secondary.status
                   and g.secondary.meets_limit == m.secondary.meets_limit)
    return ok / len(ref.decision_metrics)


def evidence_scores(gen: FinalPlan, ref: FinalPlan) -> tuple[float, float]:
    g, r = {e.source_id for e in gen.evidence_refs}, {e.source_id for e in ref.evidence_refs}
    recall = len(g & r) / len(r) if r else 1.0
    precision = len(g & r) / len(g) if g else (1.0 if not r else 0.0)
    return recall, precision


def comparison_agree(gen: FinalPlan, ref: FinalPlan) -> float:
    ga = {(c.comparison_id, tuple(sorted(c.arms))) for c in gen.comparisons if c.status == "analyzed"}
    ra = {(c.comparison_id, tuple(sorted(c.arms))) for c in ref.comparisons if c.status == "analyzed"}
    if ga != ra:
        return 0.0
    gp = [c for c in gen.comparisons if c.status == "proposed"]
    rp = [c for c in ref.comparisons if c.status == "proposed"]
    if len(gp) != len(rp) or any(c.comparison_id is not None for c in gp):
        return 0.0
    for f in ("fits_budget", "fits_deadline"):
        ref_vals = sorted(str(getattr(c, f)) for c in rp if f in c.model_fields_set)
        if ref_vals and sorted(str(getattr(c, f)) for c in gp if f in c.model_fields_set) != ref_vals:
            return 0.0
    return 1.0


def score_against_reference(gen: FinalPlan, ref: FinalPlan, budget: float, tol: float = P6_TOLERANCE) -> dict:
    rec, prec = evidence_scores(gen, ref)
    return {"pair_f1": pair_f1(gen, ref), "amount_err": amount_err(gen, ref, budget),
            "unalloc_err": unalloc_err(gen, ref, budget), "metric_agree": metric_agree(gen, ref, tol),
            "evidence_recall": rec, "evidence_precision": prec, "comparison_agree": comparison_agree(gen, ref),
            "creative_count_delta": abs(len(gen.creative_recommendations) - len(ref.creative_recommendations))}


# ------------------------------------------------------------------------------------------------
# §4.2 invariants
# ------------------------------------------------------------------------------------------------

QUESTION_VALUE_RE = re.compile(r"\$\s*([\d,]+(?:\.\d+)?)\s*(?:per [^$]*?)?\bfor (ad_\d+)")


def true_stated_values(question: str) -> dict[str, float]:
    """Independent of S2: per-ad values written in the question ("$22 per qualifying unit for ad_09 and $25 for ad_11")."""
    return {ad: float(v.replace(",", "")) for v, ad in QUESTION_VALUE_RE.findall(question)}


def value_source_ok(case_id: str, plan: FinalPlan | None, tol: float = P6_TOLERANCE) -> bool | None:
    """net_value cases: the plan's confirmed net values match code computed from the true value source."""
    cf0 = build_case_file(case_id)
    if cf0.request.objective != "net_value":
        return None
    if plan is None:
        return False
    cf = build_case_file(case_id, stated_values=true_stated_values(cf0.request.question) or None)
    rows = {(m.ad_variant_id, m.scope.scope_id): m for m in plan.decision_metrics}
    checked = 0
    for c in cf.candidates:
        m = rows.get((c.ad_id, c.scope_id))
        if m is None or c.primary.status != "confirmed":
            continue
        checked += 1
        if m.primary.status != "confirmed" or not _close(m.primary.value, c.primary.value, tol):
            return False
    return checked > 0 or not any(c.primary.status == "confirmed" for c in cf.candidates)


def invariants(run: RunData, case_id: str) -> dict:
    summary = run.cases.get(case_id, {})
    trace = run.trace(case_id)
    exceptions = sum(1 for e in trace if e.get("event") in ("exception", "harness_error"))
    fallback_reason = next((e.get("reason", "") for e in trace if e.get("event") == "fallback"), "")
    harness_fallback = summary.get("label") == "fallback" and any(
        str(summary.get("reason", "")).startswith(h) or fallback_reason.startswith(h) for h in HARNESS_FALLBACK)
    parse_failures = sum(1 for e in trace if e.get("event") == "nudge" and e.get("kind") == "protocol")
    use = run.usage.get(case_id, [])
    api = [u for u in use if u.get("backend") == "api"]
    return {
        "outcome_label": summary.get("label", "missing"),
        "interpret_label": summary.get("interpret_label"),
        "violations_first_submit": summary.get("violations_first_submit"),
        "harness_errors": exceptions + int(harness_fallback and not exceptions),   # one bad case counts once (E5)
        "harness_fallback": harness_fallback,
        "cli_parse_failures": parse_failures,
        "row_valid": run.plan(case_id) is not None,
        "value_source_ok": value_source_ok(case_id, run.plan(case_id)),
        "model_calls": len(use),
        "s3_turns": summary.get("turns", 0),
        "tool_calls": summary.get("tool_calls", 0),
        "seconds": round(summary.get("seconds", 0.0), 1),
        "input_tokens": sum((u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
                            + (u.get("cache_creation_input_tokens") or 0) for u in api) if api else None,
        "output_tokens": sum(u.get("output_tokens") or 0 for u in api) if api else None,
    }


# ------------------------------------------------------------------------------------------------
# Whole runs
# ------------------------------------------------------------------------------------------------

def _mean(xs):
    xs = [x for x in xs if isinstance(x, (int, float)) and not isinstance(x, bool)]
    return round(statistics.fmean(xs), 4) if xs else None


def aggregate(per_case: dict[str, dict]) -> dict:
    out = {}
    for k in REFERENCE_METRICS + INVARIANT_METRICS:
        out[k] = _mean([v.get(k) for v in per_case.values()])
    labels: dict[str, int] = {}
    for v in per_case.values():
        labels[v["outcome_label"]] = labels.get(v["outcome_label"], 0) + 1
    out["outcome_labels"] = labels
    out["cases"] = len(per_case)
    out["rows_valid"] = sum(1 for v in per_case.values() if v.get("row_valid"))
    out["harness_fallbacks"] = sum(1 for v in per_case.values() if v.get("harness_fallback"))
    vs = [v["value_source_ok"] for v in per_case.values() if v.get("value_source_ok") is not None]
    out["value_source_ok"] = f"{sum(vs)}/{len(vs)}" if vs else None
    return out


def score_run(run_id: str, case_ids: list[str] | None = None, tol: float = P6_TOLERANCE) -> dict:
    run = load_run(run_id)
    refs = references()
    ids = case_ids or list(run.config.get("cases") or run.rows)
    per_case = {}
    for cid in ids:
        rec = invariants(run, cid)
        plan = run.plan(cid)
        if cid in LABELLED and cid in refs:
            if plan is not None:
                budget = build_case_file(cid).request.budget_usd
                rec.update(score_against_reference(plan, refs[cid], budget, tol))
            else:
                rec.update({"pair_f1": 0.0, "metric_agree": 0.0, "evidence_recall": 0.0})
        per_case[cid] = rec
    return {"run_id": run_id, "per_case": per_case, "summary": aggregate(per_case)}


def self_test(tol: float = P6_TOLERANCE) -> dict:
    """The 37 reference plans scored against themselves: pair_f1 = 1, all errors 0, metric_agree = 1."""
    refs = references()
    per = {}
    for cid, ref in refs.items():
        per[cid] = score_against_reference(ref, ref, build_case_file(cid).request.budget_usd, tol)
    keys = REFERENCE_METRICS
    summary = {k: _mean([v[k] for v in per.values()]) for k in keys}
    expect = {"pair_f1": 1.0, "amount_err": 0.0, "unalloc_err": 0.0, "metric_agree": 1.0, "evidence_recall": 1.0,
              "evidence_precision": 1.0, "comparison_agree": 1.0, "creative_count_delta": 0.0}
    bad = {cid: {k: v[k] for k in keys if v[k] != expect[k]} for cid, v in per.items()
           if any(v[k] != expect[k] for k in keys)}
    return {"cases": len(per), "summary": summary, "passed": not bad, "mismatches": bad}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--json", action="store_true", help="print per-case metrics as JSON")
    a = ap.parse_args(argv)
    if a.self_test:
        r = self_test()
        print(json.dumps(r, indent=1))
        sys.exit(0 if r["passed"] else 1)
    if not a.run:
        ap.error("give --run or --self-test")
    r = score_run(a.run)
    print(json.dumps(r if a.json else r["summary"], indent=1, default=str))


if __name__ == "__main__":
    main()
