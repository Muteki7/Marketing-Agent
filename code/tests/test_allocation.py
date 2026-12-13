"""D13 / eval_plan S-7 and S-8: code computes the allocation (rule R1, ranked by value per dollar), the model
never writes it, gate check P9 enforces it; P6 is exact after round-half-to-even (E2)."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from helpers import case_file, context, sample_plan, sample_rows
from backends import ToolCall, Turn, Usage
from db import default_db
from loop import Recorder, plan_user_message, run_plan_step
from policy import allocate, check_plan, complete_plan, value_per_dollar
from schema import Allocation, Interpretation, PlanBody, ScopeRef


class Rule(unittest.TestCase):
    def test_reproduces_all_37_reference_allocations(self):
        for cid in sample_rows():
            ref = sample_plan(cid)
            a = allocate(context(cid))
            want = {(x.ad_variant_id, x.scope.scope_id): float(x.allocation_usd) for x in ref.allocations}
            self.assertEqual(a.amounts(), want, cid)
            self.assertEqual(a.unallocated_usd, ref.unallocated_budget_usd, cid)

    def test_explains_every_candidate(self):
        a = allocate(context("case_01"))
        self.assertEqual([r["pair"] for r in a.ranking], ["ad_13@scope_29", "ad_12@scope_110"])
        self.assertIn("ad-limit_01", a.ranking[1]["why"])
        self.assertEqual({r["pair"] for r in a.not_ranked}, {"ad_13@scope_110", "ad_12@scope_29"})

    def test_hard_stop_moves_money_down_the_ranking(self):
        ctx = context("case_01")
        interp = Interpretation.model_validate(
            {"asks": ["fund"], "hard_stops": [{"limit_id": "ad-limit_01", "quote": "Boston operations cleared"}]},
            context={"case": ctx})
        a = allocate(ctx.model_copy(update={"interpretation": interp}))
        self.assertEqual(a.amounts(), {("ad_13", "scope_29"): 110.0})
        self.assertEqual(a.unallocated_usd, 70)
        self.assertTrue(any("hard stop" in r["reason"] for r in a.not_ranked))

    def test_max_confirmed_outcomes_ranks_per_dollar(self):
        """User decision (S-7): outcomes per dollar, not raw count."""
        db = default_db()
        found = None
        for cid, r in db.requests.items():
            if r.objective != "max_confirmed_outcomes":
                continue
            a = allocate(context(cid))
            if len(a.ranking) >= 2:
                found = (cid, a)
                break
        self.assertIsNotNone(found)
        cid, a = found
        vals = [r["value_per_dollar"] for r in a.ranking]
        self.assertEqual(vals, sorted(vals, reverse=True), cid)
        cf = case_file(cid)
        top = next(c for c in cf.candidates if f"{c.ad_id}@{c.scope_id}" == a.ranking[0]["pair"])
        self.assertAlmostEqual(value_per_dollar(top, "max_confirmed_outcomes"), top.outcome.count / top.spend_usd)

    def test_net_value_ranks_per_dollar(self):
        """E1: case_12 is decided by per-dollar ranking (absolute ranking gets it wrong)."""
        a = allocate(context("case_12"))
        self.assertEqual(a.amounts(), {("ad_53", "scope_101"): 75.0, ("ad_53", "scope_46"): 50.0})


class GateAndMerge(unittest.TestCase):
    def test_p9_catches_a_different_allocation(self):
        p = sample_plan("case_01")
        swapped = p.model_copy(update={"allocations": [
            Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_110"), allocation_usd=50),
            Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_29"), allocation_usd=110)],
            "unallocated_budget_usd": 20})
        v = check_plan(swapped, context("case_01"))
        self.assertEqual([x.check for x in v], ["P9"])
        self.assertIn("ad_12@scope_110 $55", v[0].allowed)

    def test_complete_plan_uses_the_code_allocation(self):
        ctx = context("case_16")
        body = PlanBody.model_validate(sample_plan("case_16").model_dump(mode="json", exclude_unset=True))
        plan = complete_plan(body, ctx)
        self.assertEqual(check_plan(plan, ctx), [])
        self.assertEqual(plan.unallocated_budget_usd, 36)

    def test_model_sent_allocation_is_ignored(self):
        tmp = Path(tempfile.mkdtemp(prefix="alloc-"))
        try:
            d = sample_plan("case_01").model_dump(mode="json", exclude_unset=True)
            d["allocations"] = [{"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"}, "allocation_usd": 180}]
            d["unallocated_budget_usd"] = 0

            class Once:
                name, model = "api", "claude-haiku-5-5"

                def complete(self, **kw):
                    return Turn(stop="tool_use", tool_calls=[ToolCall(id="s", name="submit_plan", args=d)],
                                usage=Usage(), model=self.model)
            out = run_plan_step(Once(), context("case_01"), Recorder(tmp, "t", "api").for_case("case_01"))
            self.assertEqual(out.label, "accepted")
            self.assertEqual({(a.ad_variant_id, a.scope.scope_id): a.allocation_usd for a in out.plan.allocations},
                             {("ad_12", "scope_110"): 55, ("ad_13", "scope_29"): 110})
            self.assertEqual(out.plan.unallocated_budget_usd, 15)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_code_citations_are_merged_and_model_detail_wins(self):
        """S-10 (E3): every candidate's reports and the caps behind the amounts are added to the model's citations."""
        from schema import EvidenceRef
        ctx = context("case_01")
        body = PlanBody.model_validate(sample_plan("case_01").model_dump(mode="json", exclude_unset=True))
        body = body.model_copy(update={"evidence_refs": [
            EvidenceRef(source_id="ab-test_01", detail="model: Boston video vs text"),
            EvidenceRef(source_id="outcome-report_02", detail="model: 12 Boston video orders")]})
        plan = complete_plan(body, ctx)
        refs = {e.source_id: e.detail for e in plan.evidence_refs}
        self.assertEqual(refs["outcome-report_02"], "model: 12 Boston video orders")   # model's wording kept
        self.assertTrue({"case_01", "ab-test_01", "outcome-report_08", "secondary-report_04", "scope_29",
                         "ad-limit_01"} <= set(refs))
        self.assertEqual(len(refs), len(plan.evidence_refs))                             # no duplicates
        self.assertEqual(check_plan(plan, ctx), [])

    def test_s3_message_carries_the_allocation(self):
        msg = plan_user_message(context("case_636"))
        self.assertIn("# Allocation (computed by code; final.", msg)
        brief = json.loads(msg.split("# Allocation", 1)[1].split("\n", 1)[1].split("\n\n#", 1)[0])
        self.assertEqual(brief["available_for_test_usd"], 60)
        self.assertEqual(brief["allocations"][0]["allocation_usd"], 90)


class Rounding(unittest.TestCase):
    def test_tie_rounds_half_to_even(self):
        """E2: case_16 ad_69@scope_93 cost per outcome is exactly 3.625 and the reference reports 3.62."""
        c = case_file("case_16").candidate("ad_69", "scope_93")
        self.assertEqual(c.spend_usd / c.outcome.count, 3.625)
        self.assertEqual(c.primary.value, 3.62)

    def test_p6_is_exact(self):
        p = sample_plan("case_16")
        dms = [m.model_copy(deep=True) for m in p.decision_metrics]
        row = next(m for m in dms if (m.ad_variant_id, m.scope.scope_id) == ("ad_69", "scope_93"))
        row.primary.value = 3.63                       # half-up rounding: now a violation
        v = check_plan(p.model_copy(update={"decision_metrics": dms}), context("case_16"))
        self.assertEqual([x.check for x in v], ["P6"])


if __name__ == "__main__":
    unittest.main()
