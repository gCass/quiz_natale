import unittest
from pathlib import Path

import quiz_natale
from quiz_natale.content.categories import CATEGORIES
from quiz_natale.model.scoreboard import PODIUM


class TestCategories(unittest.TestCase):
    """Checks for hand-editing mistakes in the tiers."""

    def test_names_are_unique(self) -> None:
        names = [c.name for c in CATEGORIES]
        self.assertEqual(len(names), len(set(names)))

    def test_avatars_exist(self) -> None:
        tiers = Path(quiz_natale.__file__).parent / "static" / "img" / "tiers"
        for category in CATEGORIES:
            with self.subTest(category.name):
                self.assertTrue((tiers / category.avatar).is_file())

    def test_more_tiers_than_podium_places(self) -> None:
        self.assertGreater(len(CATEGORIES), PODIUM)
