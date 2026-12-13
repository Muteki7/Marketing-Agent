"""T0 step 1 (build_approach §10): the case file reproduces the 37 worked samples.

Port of schema_map/scripts/08_validate_samples.py, run against db.build_case_file instead of raw tables:
  * spend and qualifying outcomes of every decision_metrics row that reports them: 266/266
  * every cited outcome report is the snapshot the case file holds for its delivery: 269/269
  * every cited secondary report likewise: 270/270
  * decision_metrics pairs are exactly the case file's candidate pairs (37/37)
  * primary and secondary values, statuses and meets_limit reproduce (270/270)
"""
import json
import unittest

from helpers import case_file, sample_rows


def held_reports(cf):
    """report_id -> (kind, delivery set) for every snapshot the case file exposes."""
    out, sec = set(), set()
    for c in cf.candidates:
        out.update(c.outcome.report_ids)
        sec.update(c.secondary.report_ids)
    for o in cf.other_deliveries:
        if o.outcome_report_id:
            out.add(o.outcome_report_id)
        if o.secondary_report_id:
            sec.add(o.secondary_report_id)
    for comp in cf.comparisons:
        for arm in comp.arms:
            out.update(arm.outcome_report_ids)
            sec.update(arm.secondary_report_ids)
    for p in cf.peer_deliveries:
        out.update(o["report_id"] for o in p.outcomes)
    return out, sec


class CaseFileReproducesSamples(unittest.TestCase):
    def test_counts(self):
        spend_ok = spend_n = out_ok = out_n = 0
        cited_out_ok = cited_out_n = cited_sec_ok = cited_sec_n = 0
        metric_ok = metric_n = pairs_ok = 0
        failures = []
        for cid, row in sample_rows().items():
            cf = case_file(cid)
            held_out, held_sec = held_reports(cf)
            dms = json.loads(row["decision_metrics_json"])
            cand_pairs = {(c.ad_id, c.scope_id) for c in cf.candidates}
            dm_pairs = {(m["ad_variant_id"], m["scope"]["scope_id"]) for m in dms}
            if dm_pairs == cand_pairs:
                pairs_ok += 1
            else:
                failures.append(f"{cid} pairs: missing {dm_pairs - cand_pairs}, extra {cand_pairs - dm_pairs}")
            for m in dms:
                c = cf.candidate(m["ad_variant_id"], m["scope"]["scope_id"])
                if c is None:
                    continue
                if "spend_usd" in m:
                    spend_n += 1
                    if abs(c.spend_usd - m["spend_usd"]) < 0.005:
                        spend_ok += 1
                    else:
                        failures.append(f"{cid} {m['ad_variant_id']}@{c.scope_id} spend {c.spend_usd} vs {m['spend_usd']}")
                if "qualifying_outcomes" in m:
                    out_n += 1
                    if c.outcome.count == m["qualifying_outcomes"]:
                        out_ok += 1
                    else:
                        failures.append(f"{cid} {m['ad_variant_id']}@{c.scope_id} outcomes {c.outcome.count} "
                                        f"vs {m['qualifying_outcomes']}")
                metric_n += 1
                p, s = m["primary"], m["secondary"]
                same = (p["status"] == c.primary.status and s["status"] == c.secondary.status
                        and s["meets_limit"] == c.secondary.meets_limit
                        and (p["value"] is None) == (c.primary.value is None)
                        and (p["value"] is None or abs(p["value"] - c.primary.value) < 0.006)
                        and (s["value"] is None) == (c.secondary.value_pct is None)
                        and (s["value"] is None or abs(s["value"] - c.secondary.value_pct) < 0.006))
                metric_ok += same
                if not same:
                    failures.append(f"{cid} {m['ad_variant_id']}@{c.scope_id} metrics {p} {s} vs "
                                    f"{c.primary} {c.secondary}")
            for e in json.loads(row["evidence_refs_json"]):
                sid = e["source_id"]
                if sid.startswith("outcome-report_"):
                    cited_out_n += 1
                    cited_out_ok += sid in held_out
                    if sid not in held_out:
                        failures.append(f"{cid} cites {sid}, not a snapshot held in the case file")
                elif sid.startswith("secondary-report_"):
                    cited_sec_n += 1
                    cited_sec_ok += sid in held_sec
                    if sid not in held_sec:
                        failures.append(f"{cid} cites {sid}, not a snapshot held in the case file")
        self.assertEqual(failures, [])
        self.assertEqual((spend_ok, spend_n), (266, 266))
        self.assertEqual((out_ok, out_n), (266, 266))
        self.assertEqual((cited_out_ok, cited_out_n), (269, 269))
        self.assertEqual((cited_sec_ok, cited_sec_n), (270, 270))
        self.assertEqual((metric_ok, metric_n), (270, 270))
        self.assertEqual(pairs_ok, 37)

    def test_sample_allocations_inside_eligible_scopes_and_caps(self):
        n = 0
        for cid, row in sample_rows().items():
            cf = case_file(cid)
            for al in json.loads(row["allocations_json"]):
                c = cf.candidate(al["ad_variant_id"], al["scope"]["scope_id"])
                self.assertIsNotNone(c, f"{cid}: allocation outside the candidate pairs")
                self.assertLessEqual(al["allocation_usd"], c.pair_cap_usd + 1e-9, cid)
                n += 1
        self.assertEqual(n, 59)

    def test_read_only(self):
        from helpers import default_db
        db = default_db()
        with self.assertRaises(Exception):
            db.con.execute("CREATE TABLE cs.x (a)")


class StrictAdLimitRule(unittest.TestCase):
    def test_d7_case_50(self):
        """case_50 ad_01 @ scope_287: ad-limit_10 ($47, signed 01-26) applies, not ad-limit_11 (01-28)."""
        cf = case_file("case_50")
        c = cf.candidate("ad_01", "scope_287")
        self.assertIsNotNone(c)
        self.assertEqual(c.ad_limit.limit_id, "ad-limit_10")
        self.assertEqual(c.ad_limit.max_spend_usd, 47)
        self.assertNotIn("ad-limit_11", cf.reason_texts)   # published after as_of: not visible


class PooledComparison(unittest.TestCase):
    def test_d9_ab_test_219(self):
        cf = case_file("case_219")
        comp = next(x for x in cf.comparisons if x.comparison_id == "ab-test_219")
        arm2 = next(a for a in comp.arms if a.arm_id == "arm_02")
        self.assertEqual(arm2.delivery_ids, ["delivery_540"])
        self.assertEqual(arm2.excluded_delivery_ids, ["delivery_541"])
        self.assertTrue(comp.arm_unbalanced_after_eligibility_filter)


class UncappedScope(unittest.TestCase):
    def test_d10_scope_329(self):
        cf = case_file("case_38")
        s = cf.scope("scope_329")
        self.assertEqual(s.status, "open")
        self.assertIsNone(s.max_spend_usd)
        self.assertEqual(s.room_usd, cf.brief.total_budget_usd)
        self.assertIn("D10", s.room_source)
        self.assertTrue(cf.brief.total_budget_usd >= cf.request.budget_usd)


if __name__ == "__main__":
    unittest.main()
