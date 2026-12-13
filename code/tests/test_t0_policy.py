"""T0 step 3: G3 accepts all 37 reference plans with zero violations, plus unit tests for the paths the
samples never exercise (D7 case_50, D9 ab-test_219, D10 scope_329) and for each check, repair and fallback."""
import unittest

from helpers import case_file, context, sample_plan, sample_rows
from policy import check_plan, code_metric, fallback_row, gate, repair, PolicyViolation
from schema import (Allocation, ComparisonEntry, EvidenceRef, FinalPlan, HardStop, Interpretation, ScopeRef,
                    TestPrice)


def plan_for(ctx, allocs, comparisons=(), extra_refs=()):
    """A minimal plan built from code values, so a test isolates the one rule it is about."""
    cf, req = ctx.case_file, ctx.case_file.request
    allocations = [Allocation(ad_variant_id=a, scope=ScopeRef(scope_id=s), allocation_usd=amt) for a, s, amt in allocs]
    refs = [EvidenceRef(source_id=ctx.case_id, detail="request")]
    for a, s, _ in allocs:
        c = cf.candidate(a, s)
        if c:
            refs += [EvidenceRef(source_id=r, detail="x") for r in c.outcome.report_ids + c.secondary.report_ids]
    refs += [EvidenceRef(source_id=r, detail="x") for r in extra_refs]
    total = sum(x[2] for x in allocs)
    return FinalPlan(allocations=allocations, unallocated_budget_usd=req.budget_usd - total,
                     decision_metrics=[code_metric(c, req) for c in cf.candidates], creative_recommendations=[],
                     comparisons=list(comparisons), evidence_refs=refs, rationale="test plan")


def checks(violations):
    return sorted({v.check for v in violations})


class GateAcceptsReferences(unittest.TestCase):
    def test_all_37_zero_violations(self):
        bad = {}
        for cid in sample_rows():
            v = check_plan(sample_plan(cid), context(cid))
            if v:
                bad[cid] = [x.line() for x in v]
        self.assertEqual(bad, {})


class MutationsAreCaught(unittest.TestCase):
    """case_01 reference plan with one thing broken at a time."""

    def setUp(self):
        self.ctx = context("case_01")
        self.plan = sample_plan("case_01")

    def mutate(self, **upd):
        return self.plan.model_copy(update=upd)

    def test_p1_ineligible_or_unknown_pair(self):
        p = self.mutate(allocations=self.plan.allocations + [
            Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_999"), allocation_usd=5)],
            unallocated_budget_usd=10)
        self.assertIn("P1", checks(check_plan(p, self.ctx)))

    def test_p3_secondary_fails(self):
        p = self.mutate(allocations=[Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_110"),
                                                allocation_usd=10)], unallocated_budget_usd=170)
        self.assertIn("P3", checks(check_plan(p, self.ctx)))

    def test_p3_secondary_pending(self):
        p = self.mutate(allocations=[Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_29"),
                                                allocation_usd=10)], unallocated_budget_usd=170)
        self.assertIn("P3", checks(check_plan(p, self.ctx)))

    def test_p4_over_ad_limit(self):
        allocs = [a.model_copy(update={"allocation_usd": 56}) if a.ad_variant_id == "ad_12" else a
                  for a in self.plan.allocations]
        v = check_plan(self.mutate(allocations=allocs, unallocated_budget_usd=14), self.ctx)
        self.assertEqual(checks(v), ["P4", "P9"])
        self.assertIn("ad-limit_01", next(x for x in v if x.check == "P4").allowed)

    def test_p5_unallocated(self):
        self.assertEqual(checks(check_plan(self.mutate(unallocated_budget_usd=0), self.ctx)), ["P5"])

    def test_p6_wrong_metric(self):
        dms = [m.model_copy(deep=True) for m in self.plan.decision_metrics]
        dms[1].primary.value = 7.5
        self.assertEqual(checks(check_plan(self.mutate(decision_metrics=dms), self.ctx)), ["P6"])

    def test_p7_foreign_and_future_citations(self):
        refs = self.plan.evidence_refs + [EvidenceRef(source_id="outcome-report_1354", detail="other case"),
                                          EvidenceRef(source_id="secondary-report_05", detail="after as_of")]
        v = check_plan(self.mutate(evidence_refs=refs), self.ctx)
        self.assertEqual(checks(v), ["P7"])
        self.assertEqual(len(v), 2)

    def test_p7_funded_pair_must_cite_reports(self):
        refs = [e for e in self.plan.evidence_refs if e.source_id != "secondary-report_02"]
        self.assertEqual(checks(check_plan(self.mutate(evidence_refs=refs), self.ctx)), ["P7"])

    def test_p8_analyzed_with_unknown_id(self):
        comps = [c.model_copy(update={"comparison_id": "ab-test_02"}) if c.status == "analyzed" else c
                 for c in self.plan.comparisons]
        self.assertEqual(checks(check_plan(self.mutate(comparisons=comps), self.ctx)), ["P8"])

    def test_p8_proposed_needs_null_id_and_rule(self):
        comps = [c.model_copy(update={"comparison_id": "ab-test_01", "decision_rule": ""})
                 if c.status == "proposed" else c for c in self.plan.comparisons]
        v = check_plan(self.mutate(comparisons=comps), self.ctx)
        self.assertEqual(checks(v), ["P8"])
        self.assertEqual(len(v), 2)

    def test_gate_raises_with_message(self):
        with self.assertRaises(PolicyViolation) as e:
            gate(self.mutate(unallocated_budget_usd=0), self.ctx)
        msg = e.exception.for_model()
        self.assertIn("P5 unallocated_budget_usd: found 0; allowed 15", msg)


class UntestedPaths(unittest.TestCase):
    def test_d7_case_50_cap_is_ad_limit_10(self):
        ctx = context("case_50")
        c = ctx.case_file.candidate("ad_01", "scope_287")
        over = [v for v in check_plan(plan_for(ctx, [("ad_01", "scope_287", 48)]), ctx) if v.check == "P4"]
        self.assertTrue(any("ad-limit_10" in v.allowed and "$47" in v.allowed for v in over), over)
        at = [v for v in check_plan(plan_for(ctx, [("ad_01", "scope_287", 47)]), ctx) if v.check == "P4"]
        self.assertEqual(at, [])
        self.assertEqual(c.ad_limit.max_spend_usd, 47)

    def test_d9_ab_test_219_arms(self):
        ctx = context("case_219")
        good = ComparisonEntry(status="analyzed", comparison_id="ab-test_219", arms=["arm_01", "arm_02"],
                               varied=["first sentence"], held_fixed=["offer"], finding="pooled eligible only")
        self.assertNotIn("P8", checks(check_plan(plan_for(ctx, [], [good]), ctx)))
        foreign = good.model_copy(update={"comparison_id": "ab-test_01"})
        self.assertIn("P8", checks(check_plan(plan_for(ctx, [], [foreign]), ctx)))
        bad_arm = good.model_copy(update={"arms": ["arm_01", "arm_07"]})
        self.assertIn("P8", checks(check_plan(plan_for(ctx, [], [bad_arm]), ctx)))

    def test_d10_uncapped_scope_bounded_by_budget(self):
        ctx = context("case_38")
        cands = [c for c in ctx.case_file.candidates if c.scope_id == "scope_329"]
        self.assertTrue(cands)
        c = cands[0]
        budget = ctx.budget_usd
        ok = [v for v in check_plan(plan_for(ctx, [(c.ad_id, c.scope_id, budget)]), ctx) if v.check == "P4"]
        self.assertEqual(ok, [])                       # the brief's room does not bind below the budget
        over = [v for v in check_plan(plan_for(ctx, [(c.ad_id, c.scope_id, budget + 1)]), ctx) if v.check == "P4"]
        self.assertEqual([v.where for v in over], ["budget"])

    def test_indivisible_booking(self):
        hits = [(cid, c) for cid in ("case_" + str(i) for i in range(1, 640))
                if cid in __import__("helpers").default_db().requests
                for c in case_file(cid).candidates if c.ad_limit and "indivisible" in c.ad_limit.flags]
        if not hits:
            self.skipTest("no indivisible ad-limit in force")
        cid, c = hits[0]
        ctx = context(cid)
        lim = c.ad_limit.max_spend_usd
        part = [v for v in check_plan(plan_for(ctx, [(c.ad_id, c.scope_id, lim - 1)]), ctx) if v.check == "P4"]
        self.assertTrue(any("indivisible" in v.allowed for v in part))


class InterpretationDrivenChecks(unittest.TestCase):
    def test_p2_hard_stop_from_s2(self):
        ctx = context("case_01")
        interp = Interpretation.model_validate(
            {"asks": ["fund"], "hard_stops": [{"limit_id": "ad-limit_01", "quote": "Boston operations cleared"}]},
            context={"case": ctx})
        ctx2 = ctx.model_copy(update={"interpretation": interp})
        v = check_plan(sample_plan("case_01"), ctx2)
        self.assertEqual(checks(v), ["P2", "P9"])       # the code allocation also drops the hard-stopped pair

    def test_p8_prices_require_cost_fields(self):
        ctx = context("case_636")
        quote = "$25 of media for each arm"
        interp = Interpretation.model_validate(
            {"asks": ["fund", "test"], "test_prices": [{"item": "media per arm", "usd": 25, "per_arm": True,
                                                        "quote": quote}]}, context={"case": ctx})
        ctx2 = ctx.model_copy(update={"interpretation": interp})
        self.assertEqual(check_plan(sample_plan("case_636"), ctx2), [])
        comps = [c.model_copy(update={"fits_budget": False}) for c in sample_plan("case_636").comparisons]
        v = check_plan(sample_plan("case_636").model_copy(update={"comparisons": comps}), ctx2)
        self.assertEqual(checks(v), ["P8"])


class RepairAndFallback(unittest.TestCase):
    def test_repair_fixes_a_broken_plan(self):
        ctx = context("case_01")
        p = sample_plan("case_01")
        dms = [m.model_copy(deep=True) for m in p.decision_metrics]
        dms[0].primary.value = 1.0
        broken = p.model_copy(update={
            "allocations": p.allocations + [Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_110"),
                                                       allocation_usd=40)],
            "unallocated_budget_usd": 99, "decision_metrics": dms,
            "evidence_refs": p.evidence_refs + [EvidenceRef(source_id="ad-limit_999", detail="bogus")]})
        self.assertTrue(check_plan(broken, ctx))
        fixed, changes = repair(broken, ctx)
        self.assertEqual(check_plan(fixed, ctx), [])
        self.assertTrue(any("ad_13@scope_110" in c for c in changes))
        self.assertEqual(fixed.unallocated_budget_usd, 15)

    def test_repair_clips_to_room(self):
        ctx = context("case_01")
        p = plan_for(ctx, [("ad_12", "scope_110", 80), ("ad_13", "scope_29", 150)])
        fixed, changes = repair(p, ctx)
        self.assertEqual(check_plan(fixed, ctx), [])
        amounts = {(a.ad_variant_id, a.scope.scope_id): a.allocation_usd for a in fixed.allocations}
        self.assertEqual(amounts, {("ad_12", "scope_110"): 55, ("ad_13", "scope_29"): 110})

    def test_repair_is_noop_on_references(self):
        for cid in sample_rows():
            fixed, changes = repair(sample_plan(cid), context(cid))
            self.assertEqual(check_plan(fixed, context(cid)), [], cid)
            self.assertFalse([c for c in changes if not c.startswith("decision_metrics")], (cid, changes))

    def test_fallback_rows_pass(self):
        """D8 as amended: the code allocation, code metrics and citations, nothing that needs judgment, the
        failure in the rationale. Every sample's fallback row passes P1-P9 and carries the reference allocation."""
        for cid in sample_rows():
            fb = fallback_row(context(cid), "no plan after nudge")
            self.assertEqual(check_plan(fb, context(cid)), [], cid)
            ref = sample_plan(cid)
            self.assertEqual({(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in fb.allocations},
                             {(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in ref.allocations},
                             cid)
            self.assertEqual(fb.unallocated_budget_usd, ref.unallocated_budget_usd, cid)
            self.assertEqual((fb.creative_recommendations, fb.comparisons), ([], []))
            self.assertTrue(fb.rationale.startswith("Automated fallback"), cid)
            self.assertIn("no plan after nudge", fb.rationale)

    def test_fallback_cites_the_cap_behind_each_amount(self):
        ids = {e.source_id for e in fallback_row(context("case_01"), "x").evidence_refs}
        self.assertTrue({"case_01", "scope_29", "ad-limit_01", "outcome-report_04", "secondary-report_02"} <= ids)

    def test_fallback_notes_missing_interpretation(self):
        self.assertIn("interpretation was unavailable", fallback_row(context("case_01"), "x").rationale)
        ctx = context("case_01").model_copy(update={"interpretation": Interpretation(asks=["fund"])})
        self.assertNotIn("interpretation was unavailable", fallback_row(ctx, "x").rationale)


class G2(unittest.TestCase):
    def test_rejects_bad_ids_quotes_numbers(self):
        from pydantic import ValidationError
        ctx = context("case_636")
        for bad in ({"asks": ["test"], "test_prices": [{"item": "x", "usd": 30, "per_arm": True,
                                                         "quote": "$25 of media for each arm"}]},
                    {"asks": ["test"], "test_prices": [{"item": "x", "usd": 25, "per_arm": True,
                                                         "quote": "twenty-five per arm, paraphrased"}]},
                    {"asks": ["fund"], "hard_stops": [{"limit_id": "ad-limit_10", "quote": "$25"}]},
                    {"asks": ["fund"], "stated_values": [{"ad_id": "ad_12", "usd": 25, "quote": "$25"}]}):
            with self.assertRaises(ValidationError):
                Interpretation.model_validate(bad, context={"case": ctx})


if __name__ == "__main__":
    unittest.main()
