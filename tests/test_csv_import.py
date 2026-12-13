import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from csv_import import apply_rules, parse_csv

CSV = 'Date,Merchant,Amount,Category\n2026-12-01,"Coffee, Inc.",-4.50,Food\n2026-12-01,"Coffee, Inc.",-4.50,Food\n2026-12-02,Payroll,"$2,000.00",Income\n2026-12-03,Bad Row,not-a-number,Food\n'

class Parse(unittest.TestCase):
    def test_quoted_commas_and_cents(self):
        rows, _ = parse_csv(CSV)
        self.assertEqual(rows[0].merchant, "Coffee, Inc.")
        self.assertEqual(rows[0].amount_cents, -450)
        self.assertEqual(rows[1].amount_cents, 200000)
    def test_duplicate_and_bad_row_reported(self):
        rows, errors = parse_csv(CSV)
        self.assertEqual(len(rows), 2); self.assertEqual(len(errors), 2)
    def test_category_map_and_rules(self):
        rows, _ = parse_csv(CSV, {"food": "Dining"})
        self.assertEqual(rows[0].category, "Dining")
        self.assertEqual(apply_rules(rows, [("coffee", "Cafe")])[0].category, "Cafe")

if __name__ == "__main__":
    unittest.main()
