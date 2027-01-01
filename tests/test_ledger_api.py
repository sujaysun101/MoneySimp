import unittest

from backend.ledger import validate_auth_secret, validate_double_entry


class TestMoneySimpLedger(unittest.TestCase):
    def test_balanced_journal_entry_passes(self) -> None:
        res = validate_double_entry("je-100", [
            {"account_code": "1010-CASH", "side": "debit", "amount": "125.50"},
            {"account_code": "4010-INCOME", "side": "credit", "amount": "125.50"},
        ])
        self.assertEqual(res.total_debits, "125.50")
        self.assertEqual(res.total_credits, "125.50")
        self.assertEqual(res.line_count, 2)

    def test_unbalanced_or_invalid_entry_rejected(self) -> None:
        with self.assertRaises(ValueError):
            validate_double_entry("je-101", [
                {"account_code": "1010-CASH", "side": "debit", "amount": "100.00"},
                {"account_code": "4010-INCOME", "side": "credit", "amount": "99.99"},
            ])
        with self.assertRaises(ValueError):
            validate_double_entry("je-102", [
                {"account_code": "1010-CASH", "side": "debit", "amount": "-10.00"},
                {"account_code": "4010-INCOME", "side": "credit", "amount": "-10.00"},
            ])

    def test_auth_secret_fails_closed(self) -> None:
        with self.assertRaises(RuntimeError):
            validate_auth_secret("")
        validate_auth_secret("m" * 32)


if __name__ == "__main__":
    unittest.main()
