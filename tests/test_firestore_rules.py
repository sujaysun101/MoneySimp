from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent.parent
RULES_FILE = ROOT / "firestore.rules"
ENV_EXAMPLE = ROOT / ".env.example"


class FirestoreRulesHygieneTests(unittest.TestCase):
    def test_no_unauthenticated_wildcard_allow_rules(self) -> None:
        self.assertTrue(RULES_FILE.is_file(), "firestore.rules is missing")
        rules = RULES_FILE.read_text(encoding="utf-8")
        self.assertIsNone(
            re.search(r"allow\s+[^;]*:\s*if\s+true\s*;", rules),
            "firestore.rules must never allow unconditional public access",
        )
        self.assertIn("allow read, write: if false;", rules)

    def test_user_collections_require_auth_and_owner_check(self) -> None:
        rules = RULES_FILE.read_text(encoding="utf-8")
        for collection in ("bankAccounts", "transactions", "expenses", "subscriptions", "userSyncData"):
            self.assertIn(f"match /{collection}/", rules)
        self.assertIn("request.auth != null", rules)
        self.assertIn("isOwner(resource)", rules)

    def test_env_example_has_names_only(self) -> None:
        self.assertTrue(ENV_EXAMPLE.is_file(), ".env.example is missing")
        for line in ENV_EXAMPLE.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            key, value = stripped.split("=", 1)
            self.assertEqual(value.strip(), "", f".env.example must keep '{key}' empty")


if __name__ == "__main__":
    unittest.main()
