import unittest

from quiz_natale.model.player_result import PlayerResult


class TestPlayerResult(unittest.TestCase):
    def test_to_dict_has_every_field(self) -> None:
        self.assertEqual(
            PlayerResult("Ann", 7, 2, "Fine-Tuned").to_dict(),
            {"name": "Ann", "score": 7, "position": 2, "category": "Fine-Tuned"},
        )
