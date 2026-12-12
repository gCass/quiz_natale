import unittest

from quiz_natale.model.slide import Slide


class TestSlide(unittest.TestCase):
    def test_to_dict_category_slide(self) -> None:
        self.assertEqual(
            Slide("category", "A").to_dict(), {"kind": "category", "category": "A", "player": None}
        )

    def test_to_dict_player_slide(self) -> None:
        self.assertEqual(Slide("player", "A", "Ann").to_dict()["player"], "Ann")
