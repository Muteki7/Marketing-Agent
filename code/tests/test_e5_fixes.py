"""E5 fixes: one DB connection per thread (finding 1), indivisible blocks chosen by best projected total (finding 2),
booking prices no longer force a proposed test (finding 3)."""
import sqlite3
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor

from helpers import context, sample_plan
from db import DB, build_case_file, default_db
from eval.sets import PROBE8
from policy import allocate, check_plan
from schema import Interpretation

CASES = PROBE8 + ["case_01", "case_16", "case_636"]


class OneConnectionPerThread(unittest.TestCase):
    def test_concurrent_builds_equal_single_thread_builds(self):
        """The E5 race script's check: 3 and 12 threads, each case built 4 times, all identical to serial builds."""
        serial = {c: build_case_file(c).model_dump_json() for c in CASES}
        for threads in (3, 12):
            with ThreadPoolExecutor(max_workers=threads) as pool:
                jobs = [(c, pool.submit(lambda c=c: build_case_file(c).model_dump_json())) for c in CASES * 4]
                bad = [c for c, f in jobs if f.result() != serial[c]]
            self.assertEqual(bad, [], f"{threads} threads")

    def test_each_thread_gets_its_own_db(self):
        ids = []
        t = threading.Thread(target=lambda: ids.append(id(default_db())))
        t.start()
        t.join()
        self.assertNotEqual(ids[0], id(default_db()))

    def test_sharing_a_connection_across_threads_raises(self):
        db = DB()
        errors = []

        def use():
            try:
                db.scopes("case_01")
            except sqlite3.ProgrammingError as e:
                errors.append(e)
        t = threading.Thread(target=use)
        t.start()
        t.join()
        self.assertEqual(len(errors), 1)                      # loud, never silent corruption


class TestAskNeedsQuote(unittest.TestCase):
    """E10 finding 2: 'test' stays in asks only when the question's own words ask for a test."""

    def test_unsupported_test_is_dropped(self):
        ctx = context("case_01")
        self.assertEqual(Interpretation.model_validate({"asks": ["fund", "test"]}, context={"case": ctx}).asks,
                         ["fund"])
        self.assertEqual(Interpretation.model_validate({"asks": ["test"], "test_quote": "invented words"},
                                                       context={"case": ctx}).asks, ["fund"])

    def test_quoted_test_is_kept(self):
        ctx = context("case_01")
        i = Interpretation.model_validate({"asks": ["fund", "test"], "test_quote": "propose a single opening-shot test"},
                                          context={"case": ctx})
        self.assertEqual(i.asks, ["fund", "test"])


class BlockChoice(unittest.TestCase):
    def test_case_54_books_the_block_that_buys_more(self):
        """ad_41's $150 block projects floor(150/1453.08*108)=11 orders; ad_42's $71 block projects 7."""
        a = allocate(context("case_54"))
        self.assertEqual(a.amounts(), {("ad_41", "scope_336"): 150.0})
        self.assertIn("projects a total of", a.selection)
        ranked = {r["pair"]: r for r in a.ranking}
        self.assertEqual(ranked["ad_42@scope_336"]["funded_usd"], 0)
        self.assertEqual(ranked["ad_42@scope_336"]["rank"], 1)          # still ranked first per dollar

    def test_no_block_search_without_indivisible_blocks(self):
        for cid in ("case_01", "case_12", "case_16"):
            self.assertEqual(allocate(context(cid)).selection, "", cid)


class PricesOnlyForceATestWhenAsked(unittest.TestCase):
    def setUp(self):
        self.ctx = context("case_636")
        self.prices = [{"item": "media per arm", "usd": 25, "per_arm": True, "quote": "$25 of media for each arm"}]

    def with_interp(self, asks):
        interp = Interpretation.model_validate({"asks": asks, "test_prices": self.prices,
                                                "test_quote": "Draft a controlled test of the sentence about verification"},
                                               context={"case": self.ctx})
        return self.ctx.model_copy(update={"interpretation": interp})

    def test_fund_only_request_needs_no_test(self):
        plan = sample_plan("case_636").model_copy(update={"comparisons": []})
        self.assertEqual([v.check for v in check_plan(plan, self.with_interp(["fund"]))], [])

    def test_test_request_still_needs_a_costed_test(self):
        plan = sample_plan("case_636").model_copy(update={"comparisons": []})
        self.assertIn("P8", [v.check for v in check_plan(plan, self.with_interp(["fund", "test"]))])


if __name__ == "__main__":
    unittest.main()
