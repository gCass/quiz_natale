import unittest

from sample_quiz import GOLD


class TestCategory(unittest.TestCase):
    def test_describe_gives_what_the_pages_draw(self) -> None:
        self.assertEqual(
            GOLD.describe(),
            {
                "name": "Gold",
                "description": "gold",
                "emoji": "Gold",
                "avatar": ["k.", ".k"],
                "palette": {"k": "#000"},
            },
        )
