import unittest
from pathlib import Path

import quiz_natale
from quiz_natale.content.questions import QUESTIONS

IMAGES = Path(quiz_natale.__file__).parent / "static" / "img"


class TestQuestions(unittest.TestCase):
    """Checks for hand-editing mistakes in the questions."""

    def test_two_to_four_answers(self) -> None:
        for question in QUESTIONS:
            with self.subTest(question.__name__):
                self.assertTrue(2 <= len(question.answers) <= 4)

    def test_exactly_one_correct_answer(self) -> None:
        for question in QUESTIONS:
            with self.subTest(question.__name__):
                self.assertEqual(sum(a.correct for a in question.answers), 1)

    def test_every_question_has_a_source(self) -> None:
        for question in QUESTIONS:
            with self.subTest(question.__name__):
                self.assertTrue(question.source.strip())

    def test_images_exist(self) -> None:
        images = [q.image for q in QUESTIONS] + [a.image for q in QUESTIONS for a in q.answers]
        for image in filter(None, images):
            with self.subTest(image):
                self.assertTrue((IMAGES / image).is_file())
