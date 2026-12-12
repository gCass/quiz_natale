import unittest

from quiz_natale.model.player import Player


class TestPlayer(unittest.TestCase):
    def test_clean_name_trims_and_collapses_spaces(self) -> None:
        self.assertEqual(Player.clean_name("  Anna   Maria \n"), "Anna Maria")
