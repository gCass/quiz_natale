import unittest

from sample_quiz import First


class TestAnswer(unittest.TestCase):
    def test_describe_hides_the_points(self) -> None:
        self.assertEqual(First.answers[1].describe(), {"text": "to B", "image": "b.svg"})
