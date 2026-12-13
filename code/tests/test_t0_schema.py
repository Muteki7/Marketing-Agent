"""T0 step 2: all 37 rows of sample_output.csv parse into FinalPlan, and S4 serialization round-trips them."""
import json
import unittest

from helpers import sample_rows
from schema import JSON_COLUMNS, OUTPUT_COLUMNS, FinalPlan


class SamplesParse(unittest.TestCase):
    def test_all_37_parse(self):
        rows = sample_rows()
        self.assertEqual(len(rows), 37)
        for cid, row in rows.items():
            with self.subTest(case=cid):
                FinalPlan.from_csv_row(row)

    def test_round_trip(self):
        for cid, row in sample_rows().items():
            with self.subTest(case=cid):
                out = FinalPlan.from_csv_row(row).to_csv_row(cid)
                self.assertEqual(list(out), OUTPUT_COLUMNS)
                for col in JSON_COLUMNS:
                    self.assertEqual(json.loads(out[col]), json.loads(row[col]), col)
                    self.assertNotIn("\n", out[col])
                    self.assertNotIn(", ", out[col][:2])          # compact separators
                self.assertEqual(json.loads(out["unallocated_budget_usd"]), json.loads(row["unallocated_budget_usd"]))
                self.assertEqual(out["rationale"], " ".join(row["rationale"].split()))

    def test_pending_null_and_zero_survive(self):
        row = sample_rows()["case_01"]
        out = FinalPlan.from_csv_row(row).to_csv_row("case_01")
        self.assertIn('"value":null', out["decision_metrics_json"])
        self.assertIn('"meets_limit":null', out["decision_metrics_json"])


if __name__ == "__main__":
    unittest.main()
