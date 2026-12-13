import unittest

from sample_quiz import First, Second


class TestQuestion(unittest.TestCase):
    def test_describe_lists_the_answers(self) -> None:
        self.assertEqual(
            First.describe(),
            {
                "text": "first",
                "image": "first.svg",
                "caption": "the first image",
                "answers": [
                    {"text": "to A", "image": None},
                    {"text": "to B", "image": "b.svg"},
                    {"text": "to C", "image": None},
                ],
            },
        )

    def test_describe_without_image(self) -> None:
        self.assertIsNone(Second.describe()["image"])
        self.assertIsNone(Second.describe()["caption"])
