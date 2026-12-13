"""T2 judge (eval_plan.md §5): grades the free-text fields on the problem statement's three checks.

  python code/eval/judge.py --run <run_id> --backend cli [--cases dev10]
  python code/eval/judge.py --run <run_id> --backend api --slice final --confirm-api     # the E-D2 slice

Writes code/runs/<run_id>/judge/verdicts.jsonl, plus its own usage.jsonl and traces (step JUDGE), so judge
calls are reported apart from generation in usage_report.md. The judge sees the request, the brief, a
case-file summary, the plan, and the G3 policy report; on labelled cases also the reference plan. It does not
judge the numbers (T1 and G3 do).
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Literal

CODE = Path(__file__).resolve().parents[1]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from pydantic import BaseModel, Field, ValidationError  # noqa: E402

from backends import LLMBackend, Msg  # noqa: E402
from eval.rundata import RunData, load_run, references  # noqa: E402
from eval.sets import LABELLED  # noqa: E402
from loop import Recorder, brief_validation  # noqa: E402
from policy import check_plan  # noqa: E402
from tools import inline_refs  # noqa: E402

PROMPT = Path(__file__).resolve().parent / "prompts" / "judge.md"
SLICE_SEED = 13
SLICE_RANDOM = 50


class JudgeVerdict(BaseModel):
    # E10 finding 3: text often landed in the integer 'reasoning' field; the descriptions say what goes where.
    evidence: int = Field(ge=1, le=5, description="integer score 1-5 only, no text")
    evidence_reason: str = Field(description="one line of text explaining the evidence score")
    reasoning: int = Field(ge=1, le=5, description="integer score 1-5 only, no text (the reason goes in reasoning_reason)")
    reasoning_reason: str = Field(description="one line of text explaining the reasoning score")
    decision: int = Field(ge=1, le=5, description="integer score 1-5 only, no text")
    decision_reason: str = Field(description="one line of text explaining the decision score")
    verdict: Literal["pass", "weak", "fail"]


VERDICT_TOOL = {"name": "record_verdict",
                "description": "Record the three 1-5 scores, a one-line reason for each, and the verdict.",
                "input_schema": inline_refs(JudgeVerdict.model_json_schema())}


def case_summary(ctx) -> dict:
    cf = ctx.case_file
    return {
        "scopes": [{"scope_id": s.scope_id, "status": s.status, "room_usd": s.room_usd, "region": s.region,
                    "audience": s.audience, "hint": s.ineligible_reason_hint} for s in cf.scopes],
        "candidates": [{"pair": f"{c.ad_id}@{c.scope_id}", "spend": c.spend_usd, "outcomes": c.outcome.count,
                        "outcome_status": c.outcome.status, "primary": c.primary.value,
                        "secondary_pct": c.secondary.value_pct, "secondary_status": c.secondary.status,
                        "meets_limit": c.secondary.meets_limit, "cap": c.pair_cap_usd, "proven": c.proven,
                        "blocks": c.blocks, "ad_limit": c.ad_limit.limit_id if c.ad_limit else None,
                        "ad_limit_reason": c.ad_limit.reason if c.ad_limit else None} for c in cf.candidates],
        "comparisons": [{"comparison_id": x.comparison_id, "unbalanced": x.arm_unbalanced_after_eligibility_filter,
                         "arms": [{"arm_id": a.arm_id, "deliveries": a.delivery_ids, "excluded": a.excluded_delivery_ids,
                                   "primary": a.primary.value, "secondary_pct": a.secondary_value_pct,
                                   "changed": a.changed_element[:300]} for a in x.arms]} for x in cf.comparisons],
        "ads": [{"ad_id": a.ad_id, "source": a.ad_source, "kind": a.media_kind, "cta": a.cta, "copy": a.ad_copy}
                for a in cf.ads],
        "video_segments": {v.delivery_id: v.segment_report_ids for v in cf.video},
    }


def _media(cf) -> str | None:
    """The cached vision descriptions, when they exist, so the judge can check creative claims in either arm."""
    from media_pass import media_section
    return media_section({a.ad_id: [f.path for f in a.media] for a in cf.ads if a.media})


def judge_message(run: RunData, case_id: str) -> str:
    ctx = run.context(case_id)
    cf = ctx.case_file
    plan = run.plan(case_id)
    violations = [v.line() for v in check_plan(plan, ctx)] if plan else ["no valid plan row"]
    summary = run.cases.get(case_id, {})
    repairs = [r for p in run.policy.get(case_id, []) for r in p.get("repairs", [])]
    parts = [f"# Request {case_id}", cf.request.model_dump_json(exclude={"request_set"}),
             "# Campaign brief", cf.brief.text,
             "# Case-file summary (code-built, visible at as_of)", json.dumps(case_summary(ctx), ensure_ascii=False),
             *([media] if (media := _media(cf)) else []),
             "# Plan under review", json.dumps(plan.model_dump(mode="json", exclude_unset=True) if plan else None,
                                               ensure_ascii=False),
             "# Policy gate report",
             json.dumps({"outcome_label": summary.get("label"), "reason": summary.get("reason"),
                         "violations_now": violations, "repairs_applied": repairs}, ensure_ascii=False)]
    if case_id in LABELLED and case_id in references():
        parts += ["# Reference plan (one good answer)",
                  json.dumps(references()[case_id].model_dump(mode="json", exclude_unset=True), ensure_ascii=False)]
    parts.append("Call record_verdict.")
    return "\n\n".join(parts)


JUDGE_ATTEMPTS = 3
VERDICT_FIELDS = "evidence, evidence_reason, reasoning, reasoning_reason, decision, decision_reason, verdict"


def judge_case(backend: LLMBackend, run: RunData, case_id: str, recorder: Recorder) -> JudgeVerdict | None:
    """Each retry is a fresh call: the original message plus a plain note that the previous reply was rejected and
    nothing was recorded (E4 finding 3: replaying the rejected call made the CLI model think it had recorded one)."""
    rec = recorder.for_case(case_id)
    system = PROMPT.read_text(encoding="utf-8")
    user = judge_message(run, case_id)
    rec.message("JUDGE", user)
    note = ""
    for attempt in range(1, JUDGE_ATTEMPTS + 1):
        text = user if not note else (user + "\n\n# Your previous reply was rejected\n" + note)
        turn = backend.complete(system=system, messages=[Msg(role="user", text=text)], tools=[VERDICT_TOOL],
                                force_tool=True)
        rec.usage("JUDGE", attempt, turn)
        call = next((c for c in turn.tool_calls if c.name == "record_verdict"), None)
        if call is None:
            why = turn.error or ("a reply in prose" if turn.text else f"no tool call (stop {turn.stop})")
            note = (f"It was rejected and NOTHING WAS RECORDED: {why}. No verdict exists yet for this case. Call "
                    f"record_verdict once now with all seven fields: {VERDICT_FIELDS}.")
            rec.event("judge_retry", attempt=attempt, reason=why[:300])
            continue
        try:
            v = JudgeVerdict.model_validate(call.args)
            rec.event("judge_verdict", value=v.model_dump(), attempts=attempt)
            return v
        except ValidationError as e:
            bad = brief_validation(e).removeprefix("Invalid arguments:\n").replace("\n", "; ")
            note = (f"Your record_verdict call was rejected and NOTHING WAS RECORDED. Invalid fields: {bad}. The "
                    f"scores evidence, reasoning and decision are integers 1-5; each *_reason field is one line of "
                    f"text. Call record_verdict once now with all seven fields: {VERDICT_FIELDS}.")
            rec.event("judge_retry", attempt=attempt, reason=bad[:300])
    rec.event("judge_verdict", value=None, error=f"no valid verdict after {JUDGE_ATTEMPTS} attempts")
    return None


def final_slice(run: RunData, case_ids: list[str]) -> list[str]:
    """E-D2: every repaired and fallback case, plus 50 random others (seed 13)."""
    must = [c for c in case_ids if run.cases.get(c, {}).get("label") in ("repaired", "fallback")]
    rest = sorted(c for c in case_ids if c not in must)
    picked = random.Random(SLICE_SEED).sample(rest, min(SLICE_RANDOM, len(rest)))
    return must + sorted(picked)


def judge_run(run_id: str, backend: LLMBackend, backend_name: str, case_ids: list[str]) -> Path:
    run = load_run(run_id)
    jdir = run.dir / "judge"
    recorder = Recorder(jdir, f"{run_id}-judge", backend_name)
    out = jdir / "verdicts.jsonl"
    for cid in case_ids:
        v = judge_case(backend, run, cid, recorder)
        with open(out, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps({"case_id": cid, "backend": backend_name, "model": backend.model,
                                 "verdict": v.model_dump() if v else None}) + "\n")
        print(f"{cid}: {v.verdict if v else 'no verdict'}", flush=True)
    return out


def load_verdicts(run_id: str) -> dict[str, dict]:
    p = load_run(run_id).dir / "judge" / "verdicts.jsonl"
    if not p.exists():
        return {}
    out = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            x = json.loads(line)
            out[x["case_id"]] = x            # the latest verdict per case wins
    return out


def main(argv=None):
    from backends import UsageLimitError
    from eval.sets import resolve
    from run import ALLOWED_MODELS, SETTINGS, make_backend
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    ap.add_argument("--backend", choices=["api", "cli"], default="cli")
    ap.add_argument("--model", default=SETTINGS["model"], choices=ALLOWED_MODELS)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--cases", help="a set name or comma-separated IDs (default: every case in the run)")
    g.add_argument("--slice", choices=["final"], help="the E-D2 slice: repaired + fallback + 50 random (seed 13)")
    ap.add_argument("--confirm-api", action="store_true", help="required with --backend api (spends API credits)")
    a = ap.parse_args(argv)
    if a.backend == "api" and not a.confirm_api:
        sys.exit("Refusing: --backend api spends API credits. Re-run with --confirm-api after the user's go-ahead.")
    run = load_run(a.run)
    ids = resolve(a.cases) if a.cases else list(run.config.get("cases") or run.rows)
    if a.slice == "final":
        ids = final_slice(run, ids)
    if a.backend == "cli":
        from eval.run_eval import CLI_BATCH_CAP
        if len(ids) > CLI_BATCH_CAP:
            sys.exit(f"Refusing: {len(ids)} judge calls exceed the CLI batch cap of {CLI_BATCH_CAP} (E-D4).")
    try:
        print(judge_run(a.run, make_backend(a.backend, a.model), a.backend, ids))
    except UsageLimitError as e:
        sys.exit(f"STOP: usage limit reached ({e}).")


if __name__ == "__main__":
    main()
