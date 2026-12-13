import unittest

from quiz_natale.content.categories import CATEGORIES


class TestCategories(unittest.TestCase):
    """Checks for hand-editing mistakes in the categories."""

    def test_names_are_unique(self) -> None:
        names = [c.name for c in CATEGORIES]
        self.assertEqual(len(names), len(set(names)))

    def test_avatars_are_square_grids_in_the_palette(self) -> None:
        for category in CATEGORIES:
            with self.subTest(category.name):
                rows = category.avatar
                self.assertEqual({len(row) for row in rows}, {len(rows)})
                used = set("".join(rows)) - {"."}
                self.assertLessEqual(used, set(category.palette))

    def test_seats_are_positive_or_unlimited(self) -> None:
        for category in CATEGORIES:
            with self.subTest(category.name):
                self.assertTrue(category.seats is None or category.seats > 0)
