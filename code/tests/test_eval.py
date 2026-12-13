"""Step 5: the eval harness, with no model calls (build_approach §10 step 5).

  * self-test: the 37 reference plans scored against themselves give pair_f1 = 1, errors 0, metric_agree = 1
  * the fixed sets partition the 37 samples; the few-shot pool is the dev split
  * run_eval's safeguards: --confirm-api, the CLI batch cap, blocked and unknown variants
  * the pipeline end to end on a scripted backend: run_batch -> score_run -> verdicts -> judge -> usage report
"""
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from helpers import CODE, sample_rows
import run as runmod
from backends import ToolCall, Turn, Usage
from eval import run_eval
from eval.judge import final_slice, judge_run, load_verdicts
from eval.rundata import load_run
from eval.score_t1 import self_test, score_run, true_stated_values
from eval.sets import API3, DEV10, DEV25, HOLDOUT12, LABELLED, PROBE8
from eval.verdicts import write_evaluation
from schema import FinalPlan


class SelfTest(unittest.TestCase):
    def test_references_score_perfectly_against_themselves(self):
        r = self_test()
        self.assertTrue(r["passed"], r["mismatches"])
        self.assertEqual(r["cases"], 37)
        self.assertEqual(r["summary"]["pair_f1"], 1.0)
        self.assertEqual(r["summary"]["metric_agree"], 1.0)
        self.assertEqual(r["summary"]["amount_err"], 0.0)
        self.assertEqual(r["summary"]["unalloc_err"], 0.0)


class Sets(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(len(DEV25), 25)
        self.assertEqual(len(HOLDOUT12), 12)
        self.assertFalse(set(DEV25) & set(HOLDOUT12))
        self.assertEqual(set(DEV25) | set(HOLDOUT12), set(sample_rows()))
        self.assertTrue(set(DEV10) <= set(DEV25) and set(API3) <= set(DEV10))
        self.assertFalse(set(PROBE8) & LABELLED)

    def test_few_shot_pool_is_dev_only(self):
        self.assertEqual(runmod.FEW_SHOT_POOL, DEV25)

    def test_few_shot_never_uses_the_case_itself(self):
        from db import default_db
        ex = runmod.few_shot_examples("case_01", 2, default_db())
        self.assertEqual(len(ex), 2)
        self.assertFalse(any("Example case_01 " in e for e in ex))
        self.assertEqual(runmod.few_shot_examples("case_01", 0, default_db()), [])

    def test_true_stated_values(self):
        q = ("The signed contribution terms published and effective on 2026-12-15 are $22 per qualifying unit for "
             "ad_09 and $25 for ad_11.")
        self.assertEqual(true_stated_values(q), {"ad_09": 22.0, "ad_11": 25.0})


class Guards(unittest.TestCase):
    def test_api_needs_confirmation(self):
        with self.assertRaises(run_eval.Refused):
            run_eval.check_guards("E9", "api", 3, 0, confirm_api=False)
        run_eval.check_guards("E9", "api", 3, 0, confirm_api=True)

    def test_api_experiments_need_api(self):
        with self.assertRaises(run_eval.Refused):
            run_eval.check_guards("E10", "cli", 12, 0, confirm_api=True)

    def test_cli_cap(self):
        self.assertEqual(run_eval.CLI_BATCH_CAP, 30)                                # raised after E3 (E-D4)
        run_eval.check_guards("E4", "cli", 30, 0, confirm_api=False)                # dev10 x 3
        with self.assertRaises(run_eval.Refused):
            run_eval.check_guards("E4", "cli", 31, 0, confirm_api=False)
        with self.assertRaises(run_eval.Refused):
            run_eval.check_guards("E3", "cli", 10, 31, confirm_api=False)           # judge calls too

    def test_variants(self):
        self.assertEqual(run_eval.parse_variants(["few_shot=on", "max_turns=6"]), {"few_shot": 2, "max_turns": 6})
        with self.assertRaises(run_eval.Refused):
            run_eval.parse_variants(["media=content"])                              # unknown value
        self.assertEqual(run_eval.parse_variants(["media=off"]), {"media_descriptions": False})
        if not (CODE / "media_cache" / "descriptions.json").exists():
            with self.assertRaises(run_eval.Refused):
                run_eval.parse_variants(["media=descriptions"])                     # needs the vision cache
        with self.assertRaises(run_eval.Refused):
            run_eval.parse_variants(["temperature=0"])

    def test_models_restricted(self):
        with self.assertRaises(ValueError):
            runmod.make_backend("api", "claude-opus-5-5")


class JudgeRetry(unittest.TestCase):
    """E4 finding 3 (case_03 r1): text in an integer field, then prose. Retries are fresh calls with a plain note."""

    def setUp(self):
        self.run_id = "test-eval-judgeretry"
        self.run_dir = CODE / "runs" / self.run_id
        shutil.rmtree(self.run_dir, ignore_errors=True)
        runmod.run_batch(["case_01"], "api", "claude-haiku-5-5", run_id=self.run_id, backend=ReferenceBackend())

    def tearDown(self):
        shutil.rmtree(self.run_dir, ignore_errors=True)

    def test_rejected_then_prose_then_valid(self):
        from eval.judge import judge_case
        from loop import Recorder
        good = {"evidence": 5, "evidence_reason": "e", "reasoning": 4, "reasoning_reason": "r", "decision": 4,
                "decision_reason": "d", "verdict": "pass"}
        bad = dict(good, reasoning="The reasoning is solid.")
        del bad["reasoning_reason"]
        seen = []

        class Scripted:
            name, model = "cli", "claude-haiku-5-5"
            steps = [Turn(stop="tool_use", tool_calls=[ToolCall(id="a", name="record_verdict", args=bad)]),
                     Turn(stop="end_turn", text="The verdict was already recorded."),
                     Turn(stop="tool_use", tool_calls=[ToolCall(id="c", name="record_verdict", args=good)])]

            def complete(self, *, system, messages, tools, force_tool):
                seen.append(messages)
                return self.steps[len(seen) - 1].model_copy(update={"usage": Usage(), "model": self.model})

        v = judge_case(Scripted(), load_run(self.run_id), "case_01",
                       Recorder(self.run_dir / "judge", "j", "cli"))
        self.assertEqual(v.verdict, "pass")
        self.assertEqual([len(m) for m in seen], [1, 1, 1])                 # each attempt is a fresh, single message
        self.assertIn("NOTHING WAS RECORDED", seen[1][0].text)
        self.assertIn("reasoning", seen[1][0].text)
        self.assertIn("reasoning_reason", seen[1][0].text)
        self.assertIn("NOTHING WAS RECORDED", seen[2][0].text)

    def test_usage_limit_while_judging_keeps_partial_results(self):
        from unittest import mock
        from backends import UsageLimitError
        from eval import judge as judgemod

        real_judge_run = judgemod.judge_run

        def judge_one_then_stop(rid, backend, backend_name, ids):
            real_judge_run(rid, ReferenceBackend(), "api", ids[:1])
            raise UsageLimitError("You've hit your session limit")
        score = {"per_case": {"case_01": {}}}
        with mock.patch.object(judgemod, "judge_run", side_effect=judge_one_then_stop) as m:
            stopped = run_eval.judge_step(self.run_id, ["case_01"], "E4", None, "cli", score)
        self.assertTrue(stopped)
        self.assertEqual(m.call_count, 1)
        self.assertEqual(score["per_case"]["case_01"]["judge_reasoning"], 4)   # the verdict written before the stop


class RewrittenRules(unittest.TestCase):
    """S-13: E6, E8 and E9 use evidence_recall / comparison_agree / judge_reasoning, not the saturated pair_f1."""

    def agg(self, rec, judge=None, per_case=None):
        m = {"evidence_recall": {"mean": rec, "min": rec, "max": rec, "spread": 0.0},
             "comparison_agree": {"mean": 1.0, "min": 1.0, "max": 1.0, "spread": 0.0},
             "violations_first_submit": {"mean": 0.0, "min": 0, "max": 0, "spread": 0.0},
             "pair_f1": {"mean": 1.0, "min": 1.0, "max": 1.0, "spread": 0.0}}
        if judge is not None:
            m["judge_reasoning"] = {"mean": judge, "min": judge, "max": judge, "spread": 0.0}
        return {"metrics": m, "per_case": per_case or {}}

    def test_e6(self):
        base = self.agg(0.90, judge=3.5)
        base["metrics"]["evidence_recall"]["spread"] = 0.02
        self.assertEqual(run_eval.rule_vs_baseline("E6", self.agg(0.95, judge=3.5), base)[0], "adopt")
        self.assertTrue(run_eval.rule_vs_baseline("E6", self.agg(0.91, judge=3.5), base)[0].startswith("do not"))

    def test_e8(self):
        base = self.agg(0.90)
        base["metrics"]["evidence_recall"]["spread"] = 0.03
        self.assertEqual(run_eval.rule_vs_baseline("E8", self.agg(0.88), base)[0], "pass")
        self.assertTrue(run_eval.rule_vs_baseline("E8", self.agg(0.80), base)[0].startswith("fail"))

    def test_e9(self):
        row = lambda r: {"evidence_recall": {"mean": r, "min": r, "max": r},  # noqa: E731
                         "comparison_agree": {"mean": 1.0, "min": 1.0, "max": 1.0}, "labels": ["accepted"]}
        base = self.agg(0.9, per_case={"case_01": {"evidence_recall": {"mean": 0.9, "min": 0.85, "max": 0.95},
                                                   "comparison_agree": {"mean": 1.0, "min": 1.0, "max": 1.0}}})
        self.assertEqual(run_eval.rule_vs_baseline("E9", self.agg(0.9, per_case={"case_01": row(0.9)}), base)[0],
                         "pass")
        self.assertTrue(run_eval.rule_vs_baseline("E9", self.agg(0.7, per_case={"case_01": row(0.7)}),
                                                  base)[0].startswith("fail"))


class ReferenceBackend:
    """S2: a bare interpretation. S3: submits the case's reference plan. Judge: a fixed verdict."""
    name = "api"
    model = "claude-haiku-5-5"

    def complete(self, *, system, messages, tools, force_tool):
        names = [t["name"] for t in tools]
        u = Usage(input_tokens=1000, output_tokens=200, cache_read_input_tokens=500, cache_creation_input_tokens=100)
        if "record_interpretation" in names:
            call = ToolCall(id="i1", name="record_interpretation", args={"asks": ["fund"]})
        elif "record_verdict" in names:
            call = ToolCall(id="j1", name="record_verdict", args={
                "evidence": 5, "evidence_reason": "cites the reports", "reasoning": 4, "reasoning_reason": "sound",
                "decision": 5, "decision_reason": "within limits", "verdict": "pass"})
        else:
            cid = re.search(r'"case_id":"(case_\d+)"', messages[0].text).group(1)
            plan = FinalPlan.from_csv_row(sample_rows()[cid]).model_dump(mode="json", exclude_unset=True)
            call = ToolCall(id="s1", name="submit_plan", args=plan)
        return Turn(stop="tool_use", tool_calls=[call], usage=u, model=self.model, latency_ms=1)


class Pipeline(unittest.TestCase):
    CASES = ["case_01", "case_13", "case_16"]

    def setUp(self):
        self.run_id = "test-eval-pipeline"
        self.run_dir = CODE / "runs" / self.run_id
        shutil.rmtree(self.run_dir, ignore_errors=True)
        self.tmp = Path(tempfile.mkdtemp(prefix="evalout-"))

    def tearDown(self):
        shutil.rmtree(self.run_dir, ignore_errors=True)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_end_to_end(self):
        batch = runmod.run_batch(self.CASES, "api", "claude-haiku-5-5", run_id=self.run_id,
                                 backend=ReferenceBackend(), concurrency=2)
        self.assertFalse(batch.stopped_by_usage_limit)
        self.assertEqual([r.label for r in batch.results], ["accepted"] * 3)
        raw = (self.run_dir / "output.csv").read_bytes()
        self.assertNotIn(b"\r\n", raw)

        s = score_run(self.run_id)
        self.assertEqual(s["summary"]["pair_f1"], 1.0)
        self.assertEqual(s["summary"]["metric_agree"], 1.0)
        self.assertEqual(s["summary"]["harness_errors"], 0.0)
        self.assertEqual(s["summary"]["rows_valid"], 3)

        ev = write_evaluation(self.run_id, self.tmp / "evaluation.md")
        text = ev.read_text(encoding="utf-8")
        self.assertEqual(text.count("\n## case_"), 3)
        self.assertIn("## case_13: pass", text)
        verdicts = json.loads((self.run_dir / "verdicts.json").read_text(encoding="utf-8"))
        self.assertEqual({v["verdict"] for v in verdicts}, {"pass"})

        run = load_run(self.run_id)
        self.assertEqual(sorted(final_slice(run, self.CASES)), self.CASES)        # fewer than 50: all of them
        judge_run(self.run_id, ReferenceBackend(), "api", ["case_01"])
        self.assertEqual(load_verdicts(self.run_id)["case_01"]["verdict"]["verdict"], "pass")
        text = write_evaluation(self.run_id, self.tmp / "evaluation.md").read_text(encoding="utf-8")
        self.assertIn("Judge (claude-haiku-5-5): pass", text)

        rep = runmod.usage_report(self.run_id, out_path=self.tmp / "usage_report.md",
                                  judge_dir=self.run_dir / "judge").read_text(encoding="utf-8")
        self.assertIn("## Generation (S2 interpret + S3 plan)", rep)
        self.assertIn("## Evaluation judge", rep)
        self.assertIn("| claude-haiku-5-5 | 6 |", rep)                            # 3 cases x (S2 + S3)

    def test_usage_report_refuses_cli_runs(self):
        runmod.run_batch(["case_01"], "cli", "claude-haiku-5-5", run_id=self.run_id, backend=ReferenceBackend())
        with self.assertRaises(SystemExit):
            runmod.usage_report(self.run_id, out_path=self.tmp / "u.md")


class RefusingBackend:
    name = "api"

    def __init__(self, model="claude-haiku-5-5"):
        self.model = model

    def complete(self, *, system, messages, tools, force_tool):
        return Turn(stop="refusal", error="stop_reason=refusal (category general_harms)", model=self.model,
                    usage=Usage(input_tokens=50, output_tokens=0))


class Escalation(unittest.TestCase):
    def setUp(self):
        self.run_id = "test-eval-escalation"
        self.run_dir = CODE / "runs" / self.run_id
        shutil.rmtree(self.run_dir, ignore_errors=True)

    def tearDown(self):
        shutil.rmtree(self.run_dir, ignore_errors=True)

    def test_refused_case_reruns_on_sonnet(self):
        sonnet = ReferenceBackend()
        sonnet.model = "claude-sonnet-5-5"
        b = runmod.run_batch(["case_01"], "api", "claude-haiku-5-5", run_id=self.run_id, backend=RefusingBackend(),
                             escalation_backend=sonnet)
        r = b.results[0]
        self.assertEqual((r.label, r.escalated, r.model), ("accepted", True, "claude-sonnet-5-5"))
        usage = [json.loads(x) for x in (self.run_dir / "usage.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([u["model"] for u in usage], ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-sonnet-5-5"])
        events = [json.loads(x)["event"] for x in (self.run_dir / "traces" / "case_01.jsonl").read_text(
            encoding="utf-8").splitlines()]
        self.assertIn("refusal", events)
        self.assertIn("escalate", events)

    def test_refused_twice_falls_back(self):
        b = runmod.run_batch(["case_01"], "api", "claude-haiku-5-5", run_id=self.run_id, backend=RefusingBackend(),
                             escalation_backend=RefusingBackend("claude-sonnet-5-5"))
        r = b.results[0]
        self.assertEqual((r.label, r.escalated), ("fallback", True))
        self.assertIn("refused by claude-haiku-5-5 and claude-sonnet-5-5", r.reason)
        self.assertEqual(len(json.loads(r.row["allocations_json"])), 2)   # D8 amended: the code allocation
        self.assertIn("Automated fallback", r.row["rationale"])

    def test_no_escalation_backend_falls_back(self):
        b = runmod.run_batch(["case_01"], "api", "claude-haiku-5-5", run_id=self.run_id, backend=RefusingBackend())
        self.assertEqual(b.results[0].label, "fallback")
        self.assertIn("model refused", b.results[0].reason)


class SilentPlanner:
    """S2 answers; S3 never submits a plan, so the case ends in the code-only fallback (D8)."""
    name, model = "api", "claude-haiku-5-5"

    def complete(self, *, system, messages, tools, force_tool):
        if any(t["name"] == "record_interpretation" for t in tools):
            return Turn(stop="tool_use", tool_calls=[ToolCall(id="i", name="record_interpretation",
                                                              args={"asks": ["fund"]})], usage=Usage(), model=self.model)
        return Turn(stop="end_turn", text="I would fund the video.", usage=Usage(), model=self.model)


class FallbackVerdict(unittest.TestCase):
    def setUp(self):
        self.run_id = "test-eval-fallback"
        self.run_dir = CODE / "runs" / self.run_id
        shutil.rmtree(self.run_dir, ignore_errors=True)
        self.tmp = Path(tempfile.mkdtemp(prefix="fbverdict-"))

    def tearDown(self):
        shutil.rmtree(self.run_dir, ignore_errors=True)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_code_only_fallback_gets_its_own_verdict(self):
        b = runmod.run_batch(["case_01"], "api", "claude-haiku-5-5", run_id=self.run_id, backend=SilentPlanner())
        self.assertEqual(b.results[0].label, "fallback")
        text = write_evaluation(self.run_id, self.tmp / "evaluation.md").read_text(encoding="utf-8")
        self.assertIn("## case_01: fallback_code_only", text)
        self.assertIn("| fallback_code_only | 1 |", text)
        row = load_run(self.run_id).plan("case_01")
        self.assertEqual(len(row.allocations), 2)
        self.assertNotIn("interpretation was unavailable", row.rationale)   # S2 succeeded, so its stops applied


class EnvFile(unittest.TestCase):
    def test_load_env_file_does_not_override(self):
        import os
        from backends import load_env_file
        tmp = Path(tempfile.mkdtemp(prefix="envtest-"))
        try:
            p = tmp / ".env"
            p.write_text("# comment\nORCH_TEST_A=one\nexport ORCH_TEST_B='two'\nORCH_TEST_C=\"three\"\n", encoding="utf-8")
            os.environ["ORCH_TEST_C"] = "kept"
            load_env_file(p)
            self.assertEqual((os.environ["ORCH_TEST_A"], os.environ["ORCH_TEST_B"], os.environ["ORCH_TEST_C"]),
                             ("one", "two", "kept"))
        finally:
            for k in ("ORCH_TEST_A", "ORCH_TEST_B", "ORCH_TEST_C"):
                os.environ.pop(k, None)
            shutil.rmtree(tmp, ignore_errors=True)


class OfflineTools(unittest.TestCase):
    def test_allocation_rules_respect_caps(self):
        from db import build_case_file
        from eval.offline import allocation_rules as ar
        from policy import check_plan
        from helpers import context
        for cid in ("case_01", "case_16", "case_12"):
            cf = build_case_file(cid)
            for name, fn in ar.rules([0.25]).items():
                allocs = fn(cf)
                plan = ar.as_plan(cf, allocs)
                bad = [v for v in check_plan(plan, context(cid)) if v.check in ("P1", "P2", "P3", "P4", "P5")]
                self.assertEqual(bad, [], (cid, name))

    def test_tolerance_sweep_runs(self):
        from eval.offline import tolerance
        r = tolerance.sweep()
        self.assertEqual(r["cases"], 37)
        self.assertIn("half_up", r["rounding_matches"])


if __name__ == "__main__":
    unittest.main()
