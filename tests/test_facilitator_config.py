import unittest

import company_api


class FacilitatorUrlTests(unittest.TestCase):
    def test_defaults_to_payai_production_facilitator(self):
        self.assertEqual(
            company_api._facilitator_url({}),
            "https://facilitator.payai.network",
        )

    def test_explicit_override_is_preserved(self):
        self.assertEqual(
            company_api._facilitator_url(
                {"X402_FACILITATOR_URL": "https://facilitator.example.test"}
            ),
            "https://facilitator.example.test",
        )

    def test_blank_override_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "cannot be blank"):
            company_api._facilitator_url({"X402_FACILITATOR_URL": "   "})


if __name__ == "__main__":
    unittest.main()
