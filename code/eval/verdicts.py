"""Deterministic verdict per scored case for evaluation/evaluation.md (eval_plan.md E-D2, §8).

  python code/eval/verdicts.py --run <run_id> [--out evaluation/evaluation.md]

Each verdict re-runs gate G3 on the written row against the rebuilt case context, and reports the problem
statement's three checks:
  Evidence  - P7: every citation is a record of this case visible at as_of; funded pairs cite their reports
  Reasoning - P6 metrics equal the code-computed values; P8 comparisons are well-formed and costed
  Decision  - P1-P5: eligible, open, proven pairs only, within caps and budget, arithmetic right
Verdicts:
  pass                the model's plan was accepted (first submit or after one retry) and the row passes G3
  pass_with_repair    the model's plan was rejected twice and code repaired it
  fallback_code_only  no valid model plan: the row is D8's code-only fallback (code allocation, metrics and
                      citations; no creative recommendations or comparisons). The allocation is valid; the
                      written analysis is missing.
  fail                no valid row, or the written row fails a policy check
The judge's verdict is added where the case is in the judge slice.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from eval.judge import load_verdicts  # noqa: E402
from eval.rundata import RunData, load_run  # noqa: E402
from policy import check_plan  # noqa: E402

DIMENSIONS = {"Evidence": {"P7"}, "Reasoning": {"P6", "P8"}, "Decision": {"P1", "P2", "P3", "P4", "P5"}}


def case_verdict(run: RunData, case_id: str) -> dict:
    summary = run.cases.get(case_id, {})
    label = summary.get("label", "missing")
    plan = run.plan(case_id)
    ctx = run.context(case_id)
    cf = ctx.case_file
    violations = check_plan(plan, ctx) if plan else []
    by_dim = {d: [v.line() for v in violations if v.check in checks] for d, checks in DIMENSIONS.items()}

    # Steps
    proven = [c for c in cf.candidates if c.proven]
    s1 = (f"{sum(s.eligible for s in cf.scopes)}/{len(cf.scopes)} scopes eligible "
          f"({sum(s.status == 'closed' for s in cf.scopes)} closed); {len(cf.candidates)} candidate pairs, "
          f"{len(proven)} proven; {len(cf.comparisons)} comparisons; {len(cf.video)} video deliveries with segments")
    interp = ctx.interpretation
    s2 = f"interpretation {summary.get('interpret_label', 'n/a')}"
    if interp:
        s2 += (f"; asks {','.join(interp.asks)}; {len(interp.stated_values)} stated values; "
               f"{len(interp.test_prices)} test prices; {len(interp.hard_stops)} hard stops"
               + (f"; result needed by {interp.test_result_needed_by}" if interp.test_result_needed_by else ""))
    tools = Counter(e["tool"] for e in run.events(case_id, "tool_call"))
    s3 = (f"{summary.get('turns', 0)} turns; tool calls: "
          + (", ".join(f"{k} x{v}" for k, v in sorted(tools.items())) or "none"))
    pol = run.policy.get(case_id, [])
    g3 = "; ".join(f"attempt {p['attempt']}: {p['outcome']}" + (f" ({len(p['violations'])} violations)"
                                                               if p["violations"] else "") for p in pol) or "no submit"
    repairs = [r for p in pol for r in p.get("repairs", [])]

    # Verdict
    if plan is None:
        verdict, reason = "fail", "no valid output row was written"
    elif violations:
        verdict, reason = "fail", f"the written row fails {len(violations)} policy checks"
    elif label == "fallback":
        verdict = "fallback_code_only"
        reason = (f"code-only fallback row (D8): the allocation is valid, the written analysis is missing; "
                  f"cause: {summary.get('reason') or 'see trace'}")
    elif label == "repaired":
        verdict, reason = "pass_with_repair", f"the model's plan was rejected twice; code repaired it ({len(repairs)} changes)"
    elif label in ("accepted", "accepted_after_retry"):
        spent = sum(float(a.allocation_usd) for a in plan.allocations)
        verdict = "pass"
        reason = (f"{label.replace('_', ' ')}: {len(plan.allocations)} allocations, ${spent:g} of "
                  f"${cf.request.budget_usd:g} funded, all from proven eligible pairs within caps")
    else:
        verdict, reason = "fail", f"unknown outcome label {label!r}"
    dims = {}
    for d, lines in by_dim.items():
        if plan is None:
            dims[d] = "not assessed (no plan)"
        elif lines:
            dims[d] = "FAIL: " + "; ".join(lines[:3]) + (f" (+{len(lines) - 3} more)" if len(lines) > 3 else "")
        else:
            dims[d] = {"Evidence": f"ok: {len(plan.evidence_refs)} citations, all records of this case visible at "
                                   f"{cf.request.as_of}; funded pairs cite their outcome and secondary reports",
                       "Reasoning": f"ok: {len(plan.decision_metrics)} metric rows equal the code values; "
                                    f"{len(plan.comparisons)} comparisons well-formed",
                       "Decision": f"ok: objective {cf.request.objective}; eligibility, caps, budget and the "
                                   f"{cf.request.secondary_metric} {cf.request.secondary_operator} "
                                   f"{cf.request.secondary_limit_pct:g}% limit respected"}[d]
    return {"case_id": case_id, "verdict": verdict, "reason": reason, "label": label, "dimensions": dims,
            "steps": {"S1": s1, "S2": s2, "S3": s3, "G3": g3}, "repairs": repairs}


def render(run_id: str, verdicts: list[dict], judge: dict[str, dict]) -> str:
    counts = Counter(v["verdict"] for v in verdicts)
    labels = Counter(v["label"] for v in verdicts)
    jcounts = Counter((judge[v["case_id"]]["verdict"] or {}).get("verdict", "none")
                      for v in verdicts if v["case_id"] in judge)
    out = [f"# Evaluation: run `{run_id}`", "",
           "One verdict per scored case. Each is deterministic: gate G3 is re-run on the written row against the "
           "case context rebuilt from the records visible at `as_of`, and grouped into the problem statement's three "
           "checks (Evidence, Reasoning, Decision). `fallback_code_only` marks a row where the model produced no valid plan "
           "and the solution wrote its code-only fallback: allocation, metrics and citations from code, no creative "
           "recommendations or comparisons. Cases in the judge slice (every repaired or fallback case plus 50 "
           "random cases, seed 13) also carry an LLM judge verdict on the free-text fields.", "",
           "| Verdict | Cases |", "| --- | ---: |"] + [f"| {k} | {counts[k]} |" for k in
                                                       ("pass", "pass_with_repair", "fallback_code_only", "fail")] + \
          ["", "Outcome labels: " + ", ".join(f"{k} {v}" for k, v in sorted(labels.items())) + "."]
    if judge:
        out.append("Judge verdicts: " + ", ".join(f"{k} {v}" for k, v in sorted(jcounts.items())) + ".")
    out.append("")
    for v in verdicts:
        out += [f"## {v['case_id']}: {v['verdict']}", "", f"Reason: {v['reason']}.", ""]
        out += [f"- {d}: {txt}" for d, txt in v["dimensions"].items()]
        out += [f"- Steps: S1 {v['steps']['S1']}. S2 {v['steps']['S2']}. S3 {v['steps']['S3']}. "
                f"G3 {v['steps']['G3']}."]
        if v["repairs"]:
            out.append("- Repairs: " + "; ".join(v["repairs"][:6]) + (" ..." if len(v["repairs"]) > 6 else ""))
        j = judge.get(v["case_id"])
        if j and j.get("verdict"):
            jv = j["verdict"]
            out.append(f"- Judge ({j.get('model')}): {jv['verdict']} (evidence {jv['evidence']}, reasoning "
                       f"{jv['reasoning']}, decision {jv['decision']}). {jv['evidence_reason']} "
                       f"{jv['reasoning_reason']} {jv['decision_reason']}")
        out.append("")
    return "\n".join(out)


def write_evaluation(run_id: str, out_path: Path | None = None, case_ids: list[str] | None = None) -> Path:
    run = load_run(run_id)
    ids = case_ids or list(run.config.get("cases") or run.rows)
    verdicts = [case_verdict(run, c) for c in ids]
    path = out_path or (ROOT / "evaluation" / "evaluation.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(run_id, verdicts, load_verdicts(run_id)) + "\n", encoding="utf-8", newline="\n")
    (run.dir / "verdicts.json").write_text(json.dumps(verdicts, indent=1), encoding="utf-8")
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", type=Path, help="default: evaluation/evaluation.md at the repository root")
    a = ap.parse_args(argv)
    print(write_evaluation(a.run, a.out))


if __name__ == "__main__":
    main()
