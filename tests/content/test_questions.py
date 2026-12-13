import unittest
from pathlib import Path

import quiz_natale
from quiz_natale.content.categories import CATEGORIES
from quiz_natale.content.questions import QUESTIONS, points

IMAGES = Path(quiz_natale.__file__).parent / "static" / "img"


class TestQuestions(unittest.TestCase):
    """Checks for hand-editing mistakes in the questions."""

    def test_two_to_four_answers(self) -> None:
        for question in QUESTIONS:
            with self.subTest(question.__name__):
                self.assertTrue(2 <= len(question.answers) <= 4)

    def test_points_for_every_category_in_range(self) -> None:
        for question in QUESTIONS:
            for answer in question.answers:
                with self.subTest(question.__name__, answer=answer.text):
                    self.assertEqual(set(answer.points), set(CATEGORIES))
                    self.assertTrue(all(0 <= p <= 3 for p in answer.points.values()))

    def test_images_exist(self) -> None:
        images = [q.image for q in QUESTIONS] + [a.image for q in QUESTIONS for a in q.answers]
        for image in filter(None, images):
            with self.subTest(image):
                self.assertTrue((IMAGES / image).is_file())

    def test_points_fills_the_missing_categories_with_zero(self) -> None:
        given = points(**{CATEGORIES[0].__name__: 3})
        self.assertEqual(given[CATEGORIES[0]], 3)
        self.assertEqual(set(given), set(CATEGORIES))
        self.assertEqual(sum(given.values()), 3)

    def test_points_refuses_an_unknown_category(self) -> None:
        with self.assertRaises(ValueError):
            points(Nope=1)
