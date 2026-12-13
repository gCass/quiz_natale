import unittest

from sample_quiz import A


class TestCategory(unittest.TestCase):
    def test_describe_gives_what_the_pages_draw(self) -> None:
        self.assertEqual(
            A.describe(),
            {
                "name": "A",
                "description": "a",
                "emoji": "a",
                "avatar": ["k.", ".k"],
                "palette": {"k": "#000"},
                "seats": None,
            },
        )
