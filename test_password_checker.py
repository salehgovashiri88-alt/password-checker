import unittest

from password_checker import evaluate_password


class EvaluatePasswordTests(unittest.TestCase):
    def test_rejects_empty_password(self):
        with self.assertRaises(ValueError):
            evaluate_password("")

    def test_returns_expected_estimate_fields(self):
        result = evaluate_password("correct horse battery staple 42")
        self.assertIn(result["score"], range(5))
        self.assertIn("feedback", result)
        self.assertIn("warning", result["feedback"])
        self.assertIn("suggestions", result["feedback"])

    def test_repeated_password_receives_valid_score(self):
        result = evaluate_password("password123")
        self.assertLessEqual(result["score"], 2)


if __name__ == "__main__":
    unittest.main()
