"""The tool loop, dispatch and its except ladder, and the Recorder (build_approach §4, §6, §8).

run_interpret()   S2 + G2: one call to record_interpretation, re-asked once on rejection
run_plan_step()   S3 + G3: drill-down tools until submit_plan is accepted; then repair, then fallback
dispatch()        validates once (case as validation context) and turns every failure into a short tool_result

loop.py sees only backends.Turn / Msg objects, never SDK types or CLI output.
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ValidationError

from backends import BackendError, LLMBackend, Msg, RefusalError, ToolCall, ToolResult, Turn
from policy import R1_TEXT, PolicyViolation, allocate, check_plan, complete_plan, fallback_row, repair
from schema import CaseContext, FinalPlan, Interpretation
from tools import REGISTRY, S2_NAMES, S3_NAMES, ToolError, tool_defs

PROMPTS = Path(__file__).resolve().parent / "prompts"
MAX_TURNS = 8
MAX_PLAN_RETRIES = 1

NUDGE_SUBMIT = "Call submit_plan with your complete plan now."
NUDGE_SHORTER = ("Your reply hit the output limit. Call submit_plan with a shorter plan: keep every required field, "
                 "but shorten evidence details and the rationale.")
NUDGE_PROTOCOL = "Reply with exactly one JSON object matching the reply protocol, with at least one tool call."
NUDGE_INTERPRET = "Call record_interpretation with your interpretation."


def load_prompt(name: str) -> str:
    return (PROMPTS / name).read_text(encoding="utf-8")


# ------------------------------------------------------------------------------------------------
# Recorder (§8): JSON lines under code/runs/<run_id>/. Never logs credentials.
# ------------------------------------------------------------------------------------------------

class Recorder:
    def __init__(self, run_dir: Path, run_id: str, backend: str):
        self.dir = Path(run_dir)
        (self.dir / "traces").mkdir(parents=True, exist_ok=True)
        self.run_id, self.backend = run_id, backend
        self._lock = threading.Lock()

    def _append(self, rel: str, obj: dict) -> None:
        line = json.dumps(obj, ensure_ascii=False, default=str)
        with self._lock, open(self.dir / rel, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")

    def for_case(self, case_id: str) -> "CaseRecorder":
        return CaseRecorder(self, case_id)


class CaseRecorder:
    def __init__(self, root: Recorder, case_id: str):
        self.root, self.case_id = root, case_id
        self._sent_hashes: set[str] = set()

    def event(self, event_name: str, **data) -> None:
        self.root._append(f"traces/{self.case_id}.jsonl", {"ts": time.time(), "run_id": self.root.run_id,
                                                            "backend": self.root.backend, "case_id": self.case_id,
                                                            "event": event_name, **data})

    def message(self, step: str, text: str) -> None:
        """The full text the first time; afterwards only its hash and size (§8)."""
        h = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
        if h in self._sent_hashes:
            self.event("user_message", step=step, sha256_16=h, chars=len(text))
        else:
            self._sent_hashes.add(h)
            self.event("user_message", step=step, sha256_16=h, chars=len(text), text=text)

    def usage(self, step: str, turn_no: int, turn: Turn) -> None:
        u = turn.usage
        self.root._append("usage.jsonl", {
            "run_id": self.root.run_id, "backend": self.root.backend, "case_id": self.case_id, "step": step,
            "turn": turn_no, "model": turn.model, "input_tokens": u.input_tokens if u else None,
            "output_tokens": u.output_tokens if u else None,
            "cache_creation_input_tokens": u.cache_creation_input_tokens if u else None,
            "cache_read_input_tokens": u.cache_read_input_tokens if u else None,
            "cost_usd_estimate": u.cost_usd_estimate if u else None, "stop_reason": turn.stop,
            "latency_ms": turn.latency_ms, "request_id": turn.request_id})
        self.event("assistant_turn", step=step, turn=turn_no, stop=turn.stop, text=turn.text[:4000],
                   tool_calls=[c.model_dump() for c in turn.tool_calls], error=turn.error)

    def tool_call(self, call: ToolCall, content: str, is_error: bool, kind: str, duration_ms: int) -> None:
        self.event("tool_call", tool=call.name, tool_use_id=call.id, args=call.args, is_error=is_error,
                   outcome=kind, duration_ms=duration_ms, result=content[:20000])

    def exception(self, call: ToolCall, e: BaseException) -> None:
        self.event("exception", tool=call.name, tool_use_id=call.id, error=repr(e),
                   traceback="".join(traceback.format_exception(e)))

    def policy(self, attempt: int, violations: list[str], repairs: list[str], outcome: str) -> None:
        self.root._append("policy.jsonl", {"run_id": self.root.run_id, "backend": self.root.backend,
                                           "case_id": self.case_id, "attempt": attempt, "violations": violations,
                                           "repairs": repairs, "outcome": outcome})


# ------------------------------------------------------------------------------------------------
# dispatch and the except ladder (§6)
# ------------------------------------------------------------------------------------------------

@dataclass
class DispatchOutcome:
    kind: Literal["ok", "validation", "policy", "tool", "internal"]
    parsed: BaseModel | None = None
    violations: list[str] = field(default_factory=list)


def brief_validation(e: ValidationError, limit: int = 5) -> str:
    lines = []
    for err in e.errors()[:limit]:
        loc = ".".join(str(x) for x in err["loc"]) or "(input)"
        msg = err["msg"].removeprefix("Value error, ")
        lines.append(f"{loc}: {msg}")
    more = len(e.errors()) - limit
    return "Invalid arguments:\n" + "\n".join(lines) + (f"\n(and {more} more)" if more > 0 else "")


def dispatch(call: ToolCall, ctx: CaseContext, rec: CaseRecorder, allowed: list[str],
             error_counts: dict | None = None) -> tuple[ToolResult, DispatchOutcome]:
    tool = REGISTRY.get(call.name) if call.name in allowed else None
    t0 = time.monotonic()
    parsed = None
    try:
        if tool is None:
            raise ToolError(f"Unknown tool '{call.name}'. Available: {', '.join(allowed)}")
        parsed = tool.args.model_validate(call.args, context={"case": ctx})
        content, is_error = tool.handler(parsed, ctx).model_dump_json(exclude_none=False), False
        outcome = DispatchOutcome("ok", parsed)
    except ValidationError as e:                      # 1. wrong shape or an ID outside the case
        content, is_error = brief_validation(e), True
        outcome = DispatchOutcome("validation")
    except PolicyViolation as e:                      # 2. submit_plan rejected by G3
        content, is_error = e.for_model(), True
        outcome = DispatchOutcome("policy", parsed, [v.line() for v in e.violations])
    except ToolError as e:                            # 3. domain problem
        content, is_error = str(e), True
        outcome = DispatchOutcome("tool")
    except Exception as e:                            # 4. sqlite3.Error or a bug: never the model's fault
        rec.exception(call, e)
        content, is_error = (f"Internal error in {call.name}; not caused by your input. "
                             "Continue with the evidence you have or use another tool."), True
        outcome = DispatchOutcome("internal")
    if is_error and error_counts is not None:
        key = (call.name, json.dumps(call.args, sort_keys=True, default=str), content)
        error_counts[key] = error_counts.get(key, 0) + 1
        if error_counts[key] >= 2:
            content += "\nThis call failed the same way twice: do not retry this call."
    rec.tool_call(call, content, is_error, outcome.kind, int((time.monotonic() - t0) * 1000))
    return ToolResult(tool_use_id=call.id, name=call.name, content=content, is_error=is_error), outcome


def _append_user_text(messages: list[Msg], text: str) -> None:
    """Add a nudge to the last user message if it is last, so roles keep alternating."""
    if messages and messages[-1].role == "user":
        last = messages[-1]
        messages[-1] = last.model_copy(update={"text": (last.text + "\n\n" + text).strip()})
    else:
        messages.append(Msg(role="user", text=text))


def _assistant_msg(turn: Turn, keep_calls: bool = True) -> Msg:
    raw = turn.raw
    if raw is not None and not keep_calls:
        raw = [b for b in raw if b.get("type") != "tool_use"]
    return Msg(role="assistant", text=turn.text, tool_calls=turn.tool_calls if keep_calls else [], raw=raw)


# ------------------------------------------------------------------------------------------------
# S2: interpret (+ G2)
# ------------------------------------------------------------------------------------------------

def interpret_user_message(ctx: CaseContext) -> str:
    cf = ctx.case_file
    req = cf.request
    reasons = "\n".join(f"- {lid} ({cf.limit_pairs.get(lid, '?')}): {txt}" for lid, txt in sorted(cf.reason_texts.items()))
    ads = ", ".join(sorted(ctx.ad_ids))
    return (f"# Request {req.case_id}\nobjective: {req.objective}; success_event: {req.success_event}; "
            f"budget_usd: {req.budget_usd:g}; as_of: {req.as_of}; decision_deadline: {req.decision_deadline}; "
            f"secondary: {req.secondary_metric} {req.secondary_operator} {req.secondary_limit_pct:g}%; "
            f"outcome_value_usd: {req.outcome_value_usd}; incentive_cost_usd: {req.incentive_cost_usd}\n\n"
            f"## Question\n{req.question}\n\n## Ads in this case\n{ads}\n\n"
            f"## Ad-limit reason texts visible at as_of (limit_id, pair, text)\n{reasons or '(none)'}\n\n"
            f"## Campaign brief\n{cf.brief.text}\n\nCall record_interpretation.")


def _salvage_interpretation(raw: dict, ctx: CaseContext) -> tuple[Interpretation, list[str]]:
    """After the re-ask also fails: keep the entries that pass G2, drop the rest."""
    dropped: list[str] = []
    asks = [a for a in (raw.get("asks") or []) if a in ("fund", "test", "creative_edit", "new_creative")] or ["fund"]
    data: dict = {"asks": asks, "notes": str(raw.get("notes") or ""), "test_quote": raw.get("test_quote")}
    for key in ("stated_values", "test_prices", "hard_stops"):
        good = []
        for item in raw.get(key) or []:
            try:
                Interpretation.model_validate({"asks": asks, key: [item]}, context={"case": ctx})
                good.append(item)
            except ValidationError:
                dropped.append(f"{key}: {json.dumps(item, default=str)[:200]}")
        data[key] = good
    try:
        Interpretation.model_validate({"asks": asks, "test_result_needed_by": raw.get("test_result_needed_by"),
                                       "test_result_needed_by_quote": raw.get("test_result_needed_by_quote")},
                                      context={"case": ctx})
        data["test_result_needed_by"] = raw.get("test_result_needed_by")
        data["test_result_needed_by_quote"] = raw.get("test_result_needed_by_quote")
    except ValidationError:
        if raw.get("test_result_needed_by"):
            dropped.append("test_result_needed_by")
    return Interpretation.model_validate(data, context={"case": ctx}), dropped


@dataclass
class InterpretOutcome:
    interpretation: Interpretation
    label: Literal["accepted", "accepted_after_retry", "salvaged", "failed"]
    dropped: list[str] = field(default_factory=list)
    calls: int = 0


def run_interpret(backend: LLMBackend, ctx: CaseContext, rec: CaseRecorder) -> InterpretOutcome:
    system = load_prompt("interpret.md")
    tools = tool_defs(S2_NAMES)
    user = interpret_user_message(ctx)
    rec.message("S2", user)
    messages = [Msg(role="user", text=user)]
    last_raw: dict | None = None
    for attempt in (1, 2):
        turn = backend.complete(system=system, messages=messages, tools=tools, force_tool=True)
        rec.usage("S2", attempt, turn)
        if turn.stop == "refusal":                         # usage is recorded first; run.py escalates the case
            raise RefusalError(turn.error or "refusal")
        call = next((c for c in turn.tool_calls if c.name == "record_interpretation"), None)
        if call is None:
            if attempt == 2:
                break
            if turn.stop in ("end_turn", "tool_use") and (turn.raw or turn.text):
                messages.append(_assistant_msg(turn, keep_calls=False))   # wrong tools are dropped, not answered
            _append_user_text(messages, NUDGE_INTERPRET if turn.stop != "error" else NUDGE_PROTOCOL)
            continue
        last_raw = call.args
        try:
            interp = Interpretation.model_validate(call.args, context={"case": ctx})
            rec.event("interpretation", attempt=attempt, accepted=True, value=interp.model_dump())
            return InterpretOutcome(interp, "accepted" if attempt == 1 else "accepted_after_retry", calls=attempt)
        except ValidationError as e:
            reasons = brief_validation(e, limit=8)
            rec.event("interpretation", attempt=attempt, accepted=False, reasons=reasons)
            if attempt == 2:
                break
            messages.append(_assistant_msg(turn))
            results = [ToolResult(tool_use_id=c.id, name=c.name, is_error=True,
                                  content=("G2 rejected the interpretation. Fix these and call record_interpretation "
                                           "again:\n" + reasons) if c.id == call.id else
                                  "Not run: only record_interpretation is available in this step.")
                       for c in turn.tool_calls]
            messages.append(Msg(role="user", tool_results=results))
    if last_raw is not None:
        interp, dropped = _salvage_interpretation(last_raw, ctx)
        rec.event("interpretation", attempt="salvage", dropped=dropped, value=interp.model_dump())
        return InterpretOutcome(interp, "salvaged", dropped, calls=2)
    interp = Interpretation(asks=["fund"], notes="S2 produced no interpretation.")
    rec.event("interpretation", attempt="failed", value=interp.model_dump())
    return InterpretOutcome(interp, "failed", calls=2)


# ------------------------------------------------------------------------------------------------
# S3: plan loop (+ G3, repair, fallback)
# ------------------------------------------------------------------------------------------------

@dataclass
class PlanOutcome:
    plan: FinalPlan
    label: Literal["accepted", "accepted_after_retry", "repaired", "fallback"]
    reason: str = ""
    turns: int = 0
    tool_calls: int = 0
    violations_first_submit: int | None = None
    repairs: list[str] = field(default_factory=list)


def allocation_brief(ctx: CaseContext) -> str:
    a = allocate(ctx)
    return json.dumps({
        "rule": R1_TEXT, "budget_usd": ctx.budget_usd,
        "allocations": [{"ad_variant_id": x.ad_variant_id, "scope_id": x.scope.scope_id,
                         "allocation_usd": x.allocation_usd} for x in a.allocations],
        "unallocated_budget_usd": a.unallocated_usd,
        "available_for_test_usd": a.unallocated_usd,
        "ranking": a.ranking, "not_ranked": a.not_ranked,
        **({"block_choice": a.selection} if a.selection else {})}, ensure_ascii=False, separators=(",", ":"))


def plan_user_message(ctx: CaseContext, examples: list[str] | None = None, media: str | None = None) -> str:
    from policy import code_metric
    cf = ctx.case_file
    metrics = [code_metric(c, cf.request).model_dump(mode="json", exclude_unset=True) for c in cf.candidates]
    body = cf.model_dump(mode="json", exclude={"brief": {"text"}, "reason_texts": True})
    interp = ctx.interpretation.model_dump(mode="json") if ctx.interpretation else None
    shots = ""
    if examples:
        shots = ("# Worked examples from other requests (for format and judgment only; their IDs and numbers do not "
                 "apply to this case)\n\n" + "\n\n".join(examples) + "\n\n")
    return (shots + "# Case file (code-built from the records visible at as_of)\n"
            + json.dumps(body, ensure_ascii=False, separators=(",", ":"))
            + "\n\n# Campaign brief\n" + cf.brief.text
            + "\n\n# Allocation (computed by code; final. Do not write allocations or unallocated_budget_usd: code "
              "adds them to your plan. Explain them in the rationale and cite the caps that set each amount.)\n"
            + allocation_brief(ctx)
            + "\n\n# Code-computed decision_metrics rows (copy these values exactly; do not recompute or re-round "
              "them; the gate checks them)\n"
            + json.dumps(metrics, ensure_ascii=False, separators=(",", ":"))
            + (("\n\n" + media) if media else "")
            + "\n\n# Interpretation of the request (S2, quotes checked)\n"
            + json.dumps(interp, ensure_ascii=False, separators=(",", ":"))
            + "\n\nUse only IDs from the case file or tool results. Finish by calling submit_plan.")


def run_plan_step(backend: LLMBackend, ctx: CaseContext, rec: CaseRecorder, max_turns: int = MAX_TURNS,
                  max_retries: int = MAX_PLAN_RETRIES, examples: list[str] | None = None,
                  media: str | None = None) -> PlanOutcome:
    system = load_prompt("plan.md")
    tools = tool_defs(S3_NAMES)
    user = plan_user_message(ctx, examples, media)
    rec.message("S3", user)
    messages = [Msg(role="user", text=user)]
    turns = n_calls = rejections = end_nudges = max_nudges = 0
    first_violations: int | None = None
    last_plan: FinalPlan | None = None
    error_counts: dict = {}
    reason = ""

    def finish(label: str, plan: FinalPlan, why: str = "", repairs: list[str] | None = None) -> PlanOutcome:
        return PlanOutcome(plan=plan, label=label, reason=why, turns=turns, tool_calls=n_calls,
                           violations_first_submit=first_violations, repairs=repairs or [])

    while turns < max_turns:
        try:
            turn = backend.complete(system=system, messages=messages, tools=tools, force_tool=True)
        except BackendError:
            raise                                              # the caller writes the fallback row (§4)
        turns += 1
        rec.usage("S3", turns, turn)
        if turn.stop == "refusal":
            raise RefusalError(turn.error or "refusal")

        if turn.stop == "max_tokens":
            max_nudges += 1
            if max_nudges >= 2:
                reason = "max_tokens twice"
                break
            rec.event("nudge", kind="max_tokens")
            _append_user_text(messages, NUDGE_SHORTER)
            continue
        if turn.stop == "error":                               # CLI protocol/parse failure
            rec.event("nudge", kind="protocol", error=turn.error)
            _append_user_text(messages, NUDGE_PROTOCOL)
            continue
        if turn.stop == "tool_use" and turn.tool_calls:
            messages.append(_assistant_msg(turn))
            results: list[ToolResult] = []
            accepted_plan: FinalPlan | None = None
            give_up = False
            for call in turn.tool_calls:
                n_calls += 1
                if accepted_plan is not None or give_up:
                    results.append(ToolResult(tool_use_id=call.id, name=call.name, is_error=True,
                                              content="Not run: the plan step has ended."))
                    continue
                res, out = dispatch(call, ctx, rec, S3_NAMES, error_counts)
                results.append(res)
                if call.name != "submit_plan":
                    continue
                if out.kind == "ok":
                    accepted_plan = complete_plan(out.parsed, ctx)
                    if first_violations is None:
                        first_violations = 0
                    rec.policy(rejections + 1, [], [], "accepted" if rejections == 0 else "accepted_after_retry")
                elif out.kind == "policy":
                    rejections += 1
                    last_plan = complete_plan(out.parsed, ctx)
                    if first_violations is None:
                        first_violations = len(out.violations)
                    rec.policy(rejections, out.violations, [], "rejected")
                    if rejections > max_retries:
                        give_up = True
            messages.append(Msg(role="user", tool_results=results))
            if accepted_plan is not None:
                return finish("accepted" if rejections == 0 else "accepted_after_retry", accepted_plan)
            if give_up:
                reason = "plan rejected after retry"
                break
            continue
        if turn.stop == "end_turn" or (turn.stop == "tool_use" and not turn.tool_calls):
            end_nudges += 1
            if end_nudges >= 2:
                reason = "no plan after nudge"
                break
            rec.event("nudge", kind="end_turn")
            if turn.raw or turn.text:
                messages.append(_assistant_msg(turn, keep_calls=False))
            _append_user_text(messages, NUDGE_SUBMIT)
            continue
        reason = f"unexpected stop: {turn.error or turn.stop}"
        break
    else:
        reason = f"max turns ({max_turns}) reached"

    if last_plan is not None:
        fixed, changes = repair(last_plan, ctx)
        remaining = check_plan(fixed, ctx)
        rec.policy(rejections + 1, [v.line() for v in remaining], changes, "repaired" if not remaining else "fallback")
        if not remaining:
            return finish("repaired", fixed, reason, changes)
        reason += "; repair left violations"
    rec.event("fallback", reason=reason)
    return finish("fallback", fallback_row(ctx, reason), reason)
