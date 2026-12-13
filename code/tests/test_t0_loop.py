"""T0 step 4b: loop.py on a scripted fake backend, covering every row of build_approach §4, with no model calls.
Also the backends' offline translation logic (API message mapping and CLI reply parsing)."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from helpers import context, sample_plan
from backends import (ApiBackend, BackendError, CliReply, Msg, ToolCall, ToolResult, Turn, Usage, key_free_env,
                      parse_cli_reply, render_history)
from loop import NUDGE_SHORTER, NUDGE_SUBMIT, Recorder, run_interpret, run_plan_step
from schema import Interpretation


class FakeBackend:
    """Returns pre-written Turns; a callable step receives the messages so far."""
    name = "api"
    model = "fake-model"

    def __init__(self, script):
        self.script = list(script)
        self.seen: list[list[Msg]] = []

    def complete(self, *, system, messages, tools, force_tool):
        self.seen.append([m.model_copy(deep=True) for m in messages])
        if not self.script:
            raise AssertionError("fake backend ran out of turns")
        step = self.script.pop(0)
        if isinstance(step, Exception):
            raise step
        t = step(messages) if callable(step) else step
        return t.model_copy(update={"usage": Usage(input_tokens=10, output_tokens=5), "model": self.model})


def submit(plan_dict, i=0):
    return Turn(stop="tool_use", tool_calls=[ToolCall(id=f"s{i}", name="submit_plan", args=plan_dict)])


def good(cid="case_01"):
    return sample_plan(cid).model_dump(mode="json", exclude_unset=True)


def bad(cid="case_01"):
    """A wrong decision-metric value (P6). Allocations sent by the model are ignored (D13), so they can't be 'bad'."""
    d = good(cid)
    d["decision_metrics"][1]["primary"]["value"] = 7.5
    return d


class LoopBase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="t0loop-"))
        self.recorder = Recorder(self.tmp, "test", "api")
        self.rec = self.recorder.for_case("case_01")
        self.ctx = context("case_01")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def policy_lines(self):
        p = self.tmp / "policy.jsonl"
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []

    def usage_lines(self):
        return [json.loads(x) for x in (self.tmp / "usage.jsonl").read_text(encoding="utf-8").splitlines()]


class PlanLoop(LoopBase):
    def test_accepted_first_submit(self):
        out = run_plan_step(FakeBackend([submit(good())]), self.ctx, self.rec)
        self.assertEqual((out.label, out.turns, out.violations_first_submit), ("accepted", 1, 0))
        self.assertEqual(out.plan.unallocated_budget_usd, 15)
        self.assertEqual(self.policy_lines()[-1]["outcome"], "accepted")
        u = self.usage_lines()[0]
        self.assertEqual((u["backend"], u["step"], u["turn"], u["input_tokens"]), ("api", "S3", 1, 10))

    def test_rejected_then_accepted(self):
        fb = FakeBackend([submit(bad(), 0), submit(good(), 1)])
        out = run_plan_step(fb, self.ctx, self.rec)
        self.assertEqual(out.label, "accepted_after_retry")
        self.assertEqual(out.violations_first_submit, 1)
        last_user = fb.seen[1][-1]
        self.assertTrue(last_user.tool_results[0].is_error)
        self.assertIn("P6", last_user.tool_results[0].content)
        self.assertEqual(last_user.tool_results[0].tool_use_id, "s0")

    def test_rejected_twice_then_repaired(self):
        out = run_plan_step(FakeBackend([submit(bad(), 0), submit(bad(), 1)]), self.ctx, self.rec)
        self.assertEqual(out.label, "repaired")
        self.assertEqual(out.plan.unallocated_budget_usd, 15)
        self.assertTrue(any("P6" in c for c in out.repairs))
        self.assertEqual([p["outcome"] for p in self.policy_lines()], ["rejected", "rejected", "repaired"])

    def test_rejected_twice_unrepairable_falls_back(self):
        ctx = context("case_636")
        interp = Interpretation.model_validate({"asks": ["fund", "test"], "test_quote": "Draft a controlled test of the sentence about verification", "test_prices": [
            {"item": "media per arm", "usd": 25, "per_arm": True, "quote": "$25 of media for each arm"}]},
            context={"case": ctx})
        ctx = ctx.model_copy(update={"interpretation": interp})
        d = good("case_636")
        d["comparisons"] = []                          # prices given but no proposed test: repair cannot invent one
        out = run_plan_step(FakeBackend([submit(d, 0), submit(d, 1)]), ctx, self.recorder.for_case("case_636"))
        self.assertEqual(out.label, "fallback")
        self.assertEqual([(a.ad_variant_id, a.allocation_usd) for a in out.plan.allocations], [("ad_139", 90)])
        self.assertEqual(out.plan.comparisons, [])
        self.assertIn("repair left violations", out.reason)

    def test_drilldown_then_submit_parallel_results_in_one_message(self):
        t1 = Turn(stop="tool_use", tool_calls=[
            ToolCall(id="a", name="get_ab_test", args={"comparison_id": "ab-test_01"}),
            ToolCall(id="b", name="get_video_segments", args={"delivery_id": "delivery_02"})])
        fb = FakeBackend([t1, submit(good())])
        out = run_plan_step(fb, self.ctx, self.rec)
        self.assertEqual(out.label, "accepted")
        self.assertEqual(out.tool_calls, 3)
        msgs = fb.seen[1]
        self.assertEqual([m.role for m in msgs], ["user", "assistant", "user"])
        self.assertEqual([r.tool_use_id for r in msgs[2].tool_results], ["a", "b"])
        self.assertEqual([r.is_error for r in msgs[2].tool_results], [False, True])

    def test_end_turn_nudged_then_accepted(self):
        fb = FakeBackend([Turn(stop="end_turn", text="Here is my plan in prose."), submit(good())])
        out = run_plan_step(fb, self.ctx, self.rec)
        self.assertEqual(out.label, "accepted")
        self.assertEqual(fb.seen[1][-1].text, NUDGE_SUBMIT)
        self.assertEqual([m.role for m in fb.seen[1]], ["user", "assistant", "user"])

    def test_end_turn_twice_falls_back(self):
        out = run_plan_step(FakeBackend([Turn(stop="end_turn", text="a"), Turn(stop="end_turn", text="b")]),
                            self.ctx, self.rec)
        self.assertEqual((out.label, out.reason), ("fallback", "no plan after nudge"))
        self.assertEqual(out.plan.unallocated_budget_usd, 15)              # D8 amended: code allocation kept
        self.assertEqual((out.plan.creative_recommendations, out.plan.comparisons), ([], []))
        self.assertIn("no plan after nudge", out.plan.rationale)

    def test_max_tokens_nudged_then_accepted(self):
        fb = FakeBackend([Turn(stop="max_tokens", text="partial"), submit(good())])
        out = run_plan_step(fb, self.ctx, self.rec)
        self.assertEqual((out.label, out.turns), ("accepted", 2))
        self.assertIn(NUDGE_SHORTER, fb.seen[1][-1].text)
        self.assertEqual([m.role for m in fb.seen[1]], ["user"])      # truncated reply is not replayed

    def test_max_tokens_twice_falls_back(self):
        out = run_plan_step(FakeBackend([Turn(stop="max_tokens"), Turn(stop="max_tokens")]), self.ctx, self.rec)
        self.assertEqual((out.label, out.reason), ("fallback", "max_tokens twice"))

    def test_other_stop_reason_falls_back(self):
        out = run_plan_step(FakeBackend([Turn(stop="other", error="stop_reason=refusal")]), self.ctx, self.rec)
        self.assertEqual(out.label, "fallback")
        self.assertIn("refusal", out.reason)

    def test_max_turns_falls_back(self):
        loop_turn = Turn(stop="tool_use", tool_calls=[ToolCall(id="m", name="get_media_info", args={"ad_id": "ad_13"})])
        out = run_plan_step(FakeBackend([loop_turn] * 3), self.ctx, self.rec, max_turns=3)
        self.assertEqual((out.label, out.reason, out.turns), ("fallback", "max turns (3) reached", 3))

    def test_cli_protocol_error_counts_as_turn(self):
        fb = FakeBackend([Turn(stop="error", error="no JSON"), submit(good())])
        out = run_plan_step(fb, self.ctx, self.rec)
        self.assertEqual((out.label, out.turns), ("accepted", 2))
        self.assertIn("exactly one JSON object", fb.seen[1][-1].text)

    def test_backend_error_propagates(self):
        with self.assertRaises(BackendError):
            run_plan_step(FakeBackend([BackendError("RateLimitError: 429")]), self.ctx, self.rec)

    def test_calls_after_accepted_submit_are_not_run(self):
        t = Turn(stop="tool_use", tool_calls=[ToolCall(id="s", name="submit_plan", args=good()),
                                              ToolCall(id="x", name="get_media_info", args={"ad_id": "ad_13"})])
        out = run_plan_step(FakeBackend([t]), self.ctx, self.rec)
        self.assertEqual(out.label, "accepted")


class RunCaseFallsBackOnBackendError(LoopBase):
    def test_run_case(self):
        import run
        fb = FakeBackend([BackendError("APIConnectionError: ")])
        r = run.run_case("case_01", fb, self.recorder)
        self.assertEqual(r.label, "fallback")
        self.assertEqual(len(json.loads(r.row["allocations_json"])), 2)
        self.assertEqual(r.row["unallocated_budget_usd"], "15")
        self.assertIn("model call failed", r.row["rationale"])


class InterpretStep(LoopBase):
    QUOTE = "Boston operations cleared up to $55"

    def rec_call(self, args, i=0):
        return Turn(stop="tool_use", tool_calls=[ToolCall(id=f"r{i}", name="record_interpretation", args=args)])

    def test_accepted(self):
        out = run_interpret(FakeBackend([self.rec_call({"asks": ["fund", "test"],
                                                        "test_quote": "propose a single opening-shot test"})]),
                            self.ctx, self.rec)
        self.assertEqual((out.label, out.interpretation.asks), ("accepted", ["fund", "test"]))

    def test_rejected_then_accepted(self):
        badq = {"asks": ["test"], "test_prices": [{"item": "x", "usd": 55, "per_arm": False, "quote": "made up $55"}]}
        goodq = {"asks": ["test"], "test_prices": [{"item": "x", "usd": 55, "per_arm": False, "quote": self.QUOTE}]}
        fb = FakeBackend([self.rec_call(badq, 0), self.rec_call(goodq, 1)])
        out = run_interpret(fb, self.ctx, self.rec)
        self.assertEqual(out.label, "accepted_after_retry")
        reask = fb.seen[1][-1].tool_results[0]
        self.assertTrue(reask.is_error)
        self.assertIn("quote is not an exact substring", reask.content)

    def test_salvage_keeps_valid_entries(self):
        mixed = {"asks": ["fund"], "test_prices": [
            {"item": "ok", "usd": 55, "per_arm": False, "quote": self.QUOTE},
            {"item": "bad", "usd": 99, "per_arm": False, "quote": self.QUOTE}]}
        out = run_interpret(FakeBackend([self.rec_call(mixed, 0), self.rec_call(mixed, 1)]), self.ctx, self.rec)
        self.assertEqual(out.label, "salvaged")
        self.assertEqual([p.item for p in out.interpretation.test_prices], ["ok"])
        self.assertEqual(len(out.dropped), 1)

    def test_no_call_nudged_then_failed(self):
        fb = FakeBackend([Turn(stop="end_turn", text="hmm"), Turn(stop="end_turn", text="hmm")])
        out = run_interpret(fb, self.ctx, self.rec)
        self.assertEqual(out.label, "failed")
        self.assertEqual(out.interpretation.asks, ["fund"])


class ApiTranslation(unittest.TestCase):
    """ApiBackend with a stub client: no network."""

    def test_messages_and_response_mapping(self):
        captured = {}

        class Block(SimpleNamespace):
            def model_dump(self, **kw):
                return {k: v for k, v in vars(self).items()}

        resp = SimpleNamespace(
            content=[Block(type="thinking", thinking="", signature="sig"), Block(type="text", text="ok"),
                     Block(type="tool_use", id="toolu_1", name="get_media_info", input={"ad_id": "ad_13"})],
            stop_reason="tool_use", model="claude-sonnet-5-5", _request_id="req_1",
            usage=SimpleNamespace(input_tokens=100, output_tokens=20, cache_creation_input_tokens=50,
                                  cache_read_input_tokens=900))

        class Msgs:
            def create(self, **kw):
                captured.update(kw)
                return resp

        client = SimpleNamespace(messages=Msgs(), beta=SimpleNamespace(messages=Msgs()))
        be = ApiBackend(model="claude-sonnet-5-5", client=client, server_fallbacks=False)
        hist = [Msg(role="user", text="case"),
                Msg(role="assistant", raw=[{"type": "thinking", "thinking": "", "signature": "s"},
                                           {"type": "tool_use", "id": "toolu_0", "name": "x", "input": {}}]),
                Msg(role="user", tool_results=[ToolResult(tool_use_id="toolu_0", name="x", content="r", is_error=True)],
                    text="nudge")]
        tools = [{"name": "a", "description": "d", "input_schema": {"type": "object"}},
                 {"name": "b", "description": "d", "input_schema": {"type": "object"}}]
        turn = be.complete(system="sys", messages=hist, tools=tools, force_tool=True)
        self.assertEqual(captured["tool_choice"], {"type": "auto"})        # Sonnet 5.5 rejects forced tool_choice
        self.assertEqual(captured["system"][0]["cache_control"], {"type": "ephemeral"})
        self.assertIn("cache_control", captured["tools"][-1])
        self.assertNotIn("cache_control", tools[-1])                      # caller's list untouched
        m = captured["messages"]
        self.assertEqual(m[1]["content"][0]["type"], "thinking")          # raw assistant replayed unchanged
        self.assertEqual(m[2]["content"][0], {"type": "tool_result", "tool_use_id": "toolu_0", "content": "r",
                                              "is_error": True})
        self.assertEqual(m[2]["content"][1], {"type": "text", "text": "nudge"})
        self.assertEqual((turn.stop, turn.text, turn.tool_calls[0].id), ("tool_use", "ok", "toolu_1"))
        self.assertEqual((turn.usage.cache_read_input_tokens, turn.request_id), (900, "req_1"))
        self.assertEqual(turn.raw[0]["type"], "thinking")

    def test_tool_choice_follows_the_no_forced_list(self):
        """Forced tool_choice is sent only to models outside NO_FORCED_TOOL_CHOICE (stub client, no network)."""
        from backends import NO_FORCED_TOOL_CHOICE
        for model, expected in (("stub-model-allowing-forced-tools", "any"), (NO_FORCED_TOOL_CHOICE[0], "auto")):
            captured = {}
            resp = SimpleNamespace(content=[], stop_reason="end_turn", model=model, _request_id=None,
                                   usage=SimpleNamespace(input_tokens=1, output_tokens=1,
                                                         cache_creation_input_tokens=0, cache_read_input_tokens=0))
            client = SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: captured.update(kw) or resp))
            ApiBackend(model=model, client=client, server_fallbacks=False).complete(
                system="s", messages=[Msg(role="user", text="x")], tools=[], force_tool=True)
            self.assertEqual(captured["tool_choice"], {"type": expected}, model)


class CliOffline(unittest.TestCase):
    def test_env_scrub(self):
        env = key_free_env({"ANTHROPIC_API_KEY": "k", "anthropic_base_url": "u", "CLAUDECODE": "1",
                            "CLAUDE_CODE_SESSION_ID": "s", "CLAUDE_CONFIG_DIR": "/c", "PATH": "/bin"})
        self.assertEqual(set(env) - {"CLAUDE_CODE_DISABLE_CLAUDE_MDS", "CLAUDE_CODE_DISABLE_AUTO_MEMORY",
                                     "DISABLE_AUTOUPDATER"}, {"CLAUDE_CONFIG_DIR", "PATH"})

    def test_parse_reply(self):
        r = parse_cli_reply('```json\n{"tool_calls":[{"name":"submit_plan","args":{"a":1}}]}\n```')
        self.assertEqual(r.tool_calls[0].name, "submit_plan")
        r = parse_cli_reply('Sure: {"tool_calls":[{"name":"x","args":{}}]} trailing')
        self.assertEqual(r.tool_calls[0].name, "x")
        for badtext in ("no json here", '{"tool_calls": []}', '{"calls": [1]}'):
            with self.assertRaises(Exception):
                parse_cli_reply(badtext)

    def test_unwraps_structured_output_wrapper(self):
        """The exact shape from E3 traces/case_12.jsonl, S2 turn 1."""
        from backends import unwrap_structured_output
        inner = [{"name": "record_interpretation", "args": {"asks": ["fund"], "hard_stops": []}}]
        wrapped = CliReply.model_validate({"tool_calls": [{"name": "StructuredOutput", "args": {"tool_calls": inner}}]})
        reply, did = unwrap_structured_output(wrapped)
        self.assertTrue(did)
        self.assertEqual([c.name for c in reply.tool_calls], ["record_interpretation"])
        self.assertEqual(reply.tool_calls[0].args["asks"], ["fund"])
        plain = CliReply.model_validate({"tool_calls": inner})
        self.assertEqual(unwrap_structured_output(plain), (plain, False))
        odd = CliReply.model_validate({"tool_calls": [{"name": "StructuredOutput", "args": {"tool_calls": "x"}}]})
        self.assertFalse(unwrap_structured_output(odd)[1])            # not a list: left for the loop to reject

    def test_history_is_marked_read_only(self):
        h = render_history([Msg(role="user", text="case"),
                            Msg(role="assistant", tool_calls=[ToolCall(id="cli-1-0", name="x", args={})]),
                            Msg(role="user", tool_results=[ToolResult(tool_use_id="cli-1-0", name="x", content="e",
                                                                      is_error=True)])])
        self.assertIn("[error] x (cli-1-0)", h)
        self.assertTrue(h.endswith("The history above is read-only. Reply with one new JSON object."))
        self.assertIn('"tool_calls"', CliReply.model_json_schema()["required"][0] and h)


if __name__ == "__main__":
    unittest.main()
