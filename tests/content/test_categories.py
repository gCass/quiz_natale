import unittest

from quiz_natale.content.categories import CATEGORIES
from quiz_natale.model.scoreboard import PODIUM


class TestCategories(unittest.TestCase):
    """Checks for hand-editing mistakes in the tiers."""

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

    def test_more_tiers_than_podium_places(self) -> None:
        self.assertGreater(len(CATEGORIES), PODIUM)
