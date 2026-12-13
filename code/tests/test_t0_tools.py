"""T0 step 4a: tools and every rung of the except ladder (build_approach §6)."""
import json
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from helpers import context, sample_plan
import tools
from backends import ToolCall
from loop import Recorder, dispatch
from tools import S3_NAMES, tool_defs


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="t0-"))
        self.rec = Recorder(self.tmp, "test", "fake").for_case("case_01")
        self.ctx = context("case_01")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def call(self, name, args, counts=None):
        return dispatch(ToolCall(id="t1", name=name, args=args), self.ctx, self.rec, S3_NAMES, counts)

    def trace(self):
        return [json.loads(x) for x in (self.tmp / "traces" / "case_01.jsonl").read_text(encoding="utf-8").splitlines()]


class ExceptLadder(Base):
    def test_ok(self):
        res, out = self.call("get_ab_test", {"comparison_id": "ab-test_01"})
        self.assertFalse(res.is_error)
        self.assertEqual(out.kind, "ok")
        self.assertEqual(json.loads(res.content)["comparison_id"], "ab-test_01")
        self.assertEqual(res.tool_use_id, "t1")

    def test_rung1_bad_shape(self):
        res, out = self.call("get_outcome_history", {"delivery": "delivery_01"})
        self.assertTrue(res.is_error)
        self.assertEqual(out.kind, "validation")
        self.assertIn("delivery_id: Field required", res.content)

    def test_rung1_id_from_another_case(self):
        res, out = self.call("get_outcome_history", {"delivery_id": "delivery_649"})
        self.assertEqual(out.kind, "validation")
        self.assertIn("delivery_649 is not a delivery of this case. Valid:", res.content)
        self.assertIn("delivery_01", res.content)

    def test_rung2_policy(self):
        bad = sample_plan("case_01").model_dump(mode="json", exclude_unset=True)
        bad["decision_metrics"][1]["primary"]["value"] = 7.5
        res, out = self.call("submit_plan", bad)
        self.assertEqual(out.kind, "policy")
        self.assertIn("P6 decision_metrics ad_12@scope_110 primary.value: found 7.5; allowed 9", res.content)
        self.assertIsNotNone(out.parsed)

    def test_rung3_domain_error(self):
        res, out = self.call("get_video_segments", {"delivery_id": "delivery_02"})   # ad_12 is text-only
        self.assertEqual(out.kind, "tool")
        self.assertIn("no video segment report", res.content)
        self.assertIn("get_media_info", res.content)

    def test_rung4_injected_exception(self):
        with mock.patch.object(tools, "_db", side_effect=sqlite3.OperationalError("disk I/O error at /secret/path")):
            res, out = self.call("get_outcome_history", {"delivery_id": "delivery_01"})
        self.assertEqual(out.kind, "internal")
        self.assertEqual(res.content, "Internal error in get_outcome_history; not caused by your input. "
                                      "Continue with the evidence you have or use another tool.")
        self.assertNotIn("secret", res.content)
        exc = [e for e in self.trace() if e["event"] == "exception"]
        self.assertEqual(len(exc), 1)
        self.assertIn("OperationalError", exc[0]["traceback"])

    def test_unknown_tool(self):
        res, out = self.call("run_sql", {"q": "select 1"})
        self.assertEqual(out.kind, "tool")
        self.assertIn("Unknown tool 'run_sql'. Available: get_outcome_history", res.content)

    def test_s2_tool_not_available_in_s3(self):
        res, out = self.call("record_interpretation", {"asks": ["fund"]})
        self.assertIn("Unknown tool", res.content)

    def test_repeated_identical_error_says_do_not_retry(self):
        counts = {}
        r1, _ = self.call("get_video_segments", {"delivery_id": "delivery_02"}, counts)
        r2, _ = self.call("get_video_segments", {"delivery_id": "delivery_02"}, counts)
        self.assertNotIn("do not retry", r1.content)
        self.assertIn("do not retry this call", r2.content)

    def test_every_call_is_traced(self):
        self.call("get_media_info", {"ad_id": "ad_13"})
        ev = [e for e in self.trace() if e["event"] == "tool_call"]
        self.assertEqual(ev[0]["tool"], "get_media_info")
        self.assertEqual(ev[0]["backend"], "fake")


class Handlers(Base):
    def test_outcome_history_marks_primary_and_latest(self):
        res, _ = self.call("get_outcome_history", {"delivery_id": "delivery_01"})
        snaps = json.loads(res.content)["snapshots"]
        prim = [s for s in snaps if s["is_primary_event"]]
        self.assertEqual([s["report_id"] for s in prim], ["outcome-report_02"])
        self.assertTrue(any(s["stage"] == "funnel" and not s["is_primary_event"] for s in snaps))

    def test_outcome_history_hides_rows_after_as_of(self):
        ctx = context("case_01")
        res, _ = dispatch(ToolCall(id="x", name="get_outcome_history", args={"delivery_id": "delivery_04"}),
                          ctx, self.rec, S3_NAMES)
        for s in json.loads(res.content)["snapshots"]:
            self.assertLessEqual(s["reported_on"], ctx.as_of)

    def test_ad_limit_detail_case_50(self):
        ctx = context("case_50")
        res, out = dispatch(ToolCall(id="x", name="get_ad_limit_detail", args={"ad_id": "ad_01", "scope_id": "scope_287"}),
                            ctx, self.rec, S3_NAMES)
        d = json.loads(res.content)
        self.assertEqual(d["in_force_limit_id"], "ad-limit_10")
        self.assertEqual({v["limit_id"] for v in d["versions"]}, {"ad-limit_09", "ad-limit_10"})

    def test_video_segments_window(self):
        res, _ = self.call("get_video_segments", {"delivery_id": "delivery_03"})
        d = json.loads(res.content)
        seg = next(s for s in d["segments"] if s["segment_report_id"] == "video-segment_02")
        self.assertEqual(seg["window"], "00:03–00:04")
        self.assertAlmostEqual(d["video_duration_s"], 10.006, places=2)

    def test_media_info(self):
        res, _ = self.call("get_media_info", {"ad_id": "ad_13"})
        f = json.loads(res.content)["files"][0]
        self.assertEqual(f["type"], "mp4")
        self.assertTrue(f["width"] and f["height"])


class ToolDefinitions(unittest.TestCase):
    def test_static_self_contained_schemas(self):
        a, b = tool_defs(S3_NAMES), tool_defs(S3_NAMES)
        self.assertEqual(json.dumps(a), json.dumps(b))           # byte-identical across calls (caching)
        self.assertNotIn("$ref", json.dumps(a))
        self.assertNotIn("$defs", json.dumps(a))
        names = [t["name"] for t in a]
        self.assertEqual(names[-1], "submit_plan")
        sp = a[-1]["input_schema"]
        self.assertEqual(set(sp["required"]), {"decision_metrics", "creative_recommendations", "comparisons",
                                              "evidence_refs", "rationale"})       # allocations come from code (D13)
        self.assertNotIn("allocations", sp["properties"])


if __name__ == "__main__":
    unittest.main()
