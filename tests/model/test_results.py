import unittest

from quiz_natale.model.player_result import PlayerResult
from quiz_natale.model.results import Results


class TestResults(unittest.TestCase):
    def test_members_in_leaderboard_order(self) -> None:
        results = Results(
            {
                "Bob": PlayerResult("Bob", 3, 1, "Gold"),
                "Ann": PlayerResult("Ann", 2, 2, "Silver"),
                "Cat": PlayerResult("Cat", 2, 2, "Silver"),
            }
        )
        self.assertEqual(results.members("Silver"), ["Ann", "Cat"])
        self.assertEqual(results.members("Bronze"), [])
