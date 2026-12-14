import unittest

from pydoctor.score import HealthScore


class HealthScoreTests(unittest.TestCase):
    def test_score_is_normalized_to_percentage(self):
        score = HealthScore()
        score.add_check("A", True, 15)
        score.add_check("B", False, 5)

        self.assertEqual(score.get_score(), 75)

    def test_all_checks_pass(self):
        score = HealthScore()
        score.add_check("A", True, 15)
        score.add_check("B", True, 5)

        self.assertEqual(score.get_score(), 100)

    def test_no_checks_returns_zero(self):
        self.assertEqual(HealthScore().get_score(), 0)

    def test_negative_weight_is_rejected(self):
        score = HealthScore()
        with self.assertRaises(ValueError):
            score.add_check("Invalid", True, -1)

    def test_details_include_possible_points(self):
        score = HealthScore()
        score.add_check("Documentation", False, 10)

        self.assertEqual(
            score.get_details(),
            [{
                "name": "Documentation",
                "status": False,
                "points": 0,
                "possible_points": 10,
            }],
        )


if __name__ == "__main__":
    unittest.main()
