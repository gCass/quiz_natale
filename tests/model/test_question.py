import unittest

from sample_quiz import First, Fourth, Second


class TestQuestion(unittest.TestCase):
    def test_correct_is_the_index_of_the_right_answer(self) -> None:
        for question, index in ((First, 1), (Second, 0), (Fourth, 3)):
            with self.subTest(question.__name__):
                self.assertEqual(question.correct(), index)

    def test_describe_lists_the_answers_without_the_correct_one(self) -> None:
        self.assertEqual(
            First.describe(),
            {
                "text": "first",
                "image": "first.svg",
                "caption": "the first image",
                "answers": [
                    {"text": "wrong", "image": None},
                    {"text": "right", "image": "b.svg"},
                    {"text": "also wrong", "image": None},
                ],
            },
        )

    def test_describe_without_image(self) -> None:
        self.assertIsNone(Second.describe()["image"])
        self.assertIsNone(Second.describe()["caption"])
