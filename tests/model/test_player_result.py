import unittest

from quiz_natale.model.player_result import PlayerResult


class TestPlayerResult(unittest.TestCase):
    def test_to_dict_has_every_field(self) -> None:
        result = PlayerResult("Ann", {"A": 3}, {"A": 60}, "A", 1, 2, 3)
        self.assertEqual(
            result.to_dict(),
            {
                "name": "Ann",
                "scores": {"A": 3},
                "ratings": {"A": 60},
                "category": "A",
                "rank": 1,
                "members": 2,
                "gap": 3,
            },
        )
