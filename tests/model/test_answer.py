import unittest

from quiz_natale.model.answer import Answer


class TestAnswer(unittest.TestCase):
    def test_describe_hides_which_is_correct(self) -> None:
        answer = Answer("yes", correct=True, image="y.svg")
        self.assertEqual(answer.describe(), {"text": "yes", "image": "y.svg"})
