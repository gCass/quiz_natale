import unittest

from sample_quiz import CATEGORIES, QUESTIONS, RIGHT, WRONG, answers_scoring

from quiz_natale.model.scoreboard import Scoreboard


class TestScoreboard(unittest.TestCase):
    def setUp(self) -> None:
        self.board = Scoreboard(QUESTIONS, CATEGORIES)

    def tiers(self, scores: dict[str, int]) -> list[tuple[str, int, int, str]]:
        """Leaderboard as (name, score, position, tier) for players with these scores."""
        results = self.board.results({name: answers_scoring(s) for name, s in scores.items()})
        return [(r.name, r.score, r.position, r.category) for r in results.players.values()]

    def test_init_needs_podium_and_a_group(self) -> None:
        with self.assertRaises(ValueError):
            Scoreboard(QUESTIONS, CATEGORIES[:3])

    def test_score_counts_correct_answers(self) -> None:
        cases = {
            "all right": (dict(enumerate(RIGHT)), 4),
            "all wrong": (dict(enumerate(WRONG)), 0),
            "missed questions": ({0: RIGHT[0], 3: RIGHT[3]}, 2),
            "none": ({}, 0),
        }
        for case, (answers, score) in cases.items():
            with self.subTest(case):
                self.assertEqual(self.board.score(answers), score)

    def test_results_podium_then_groups_by_position(self) -> None:
        self.assertEqual(
            self.tiers({"Fay": 0, "Eve": 1, "Dan": 1, "Cat": 2, "Bob": 3, "Ann": 4}),
            [
                ("Ann", 4, 1, "Gold"),
                ("Bob", 3, 2, "Silver"),
                ("Cat", 2, 3, "Bronze"),
                ("Dan", 1, 4, "High"),
                ("Eve", 1, 4, "High"),
                ("Fay", 0, 6, "Low"),
            ],
        )

    def test_results_ties_share_a_place_and_skip_the_next(self) -> None:
        self.assertEqual(
            self.tiers({"bob": 4, "Ann": 4, "Cat": 3, "Dan": 0}),
            [
                ("Ann", 4, 1, "Gold"),
                ("bob", 4, 1, "Gold"),
                ("Cat", 3, 3, "Bronze"),
                ("Dan", 0, 4, "High"),
            ],
        )

    def test_results_a_tie_that_overflows_the_podium_stays_off_it(self) -> None:
        self.assertEqual(
            self.tiers({"Ann": 4, "Bob": 3, "Cat": 2, "Dan": 2, "Eve": 1}),
            [
                ("Ann", 4, 1, "Gold"),
                ("Bob", 3, 2, "Silver"),
                ("Cat", 2, 3, "High"),
                ("Dan", 2, 3, "High"),
                ("Eve", 1, 5, "Low"),
            ],
        )

    def test_results_four_tied_for_first_all_on_the_podium(self) -> None:
        tiers = self.tiers({"Ann": 4, "Bob": 4, "Cat": 4, "Dan": 4, "Eve": 0})
        self.assertEqual([t[3] for t in tiers], ["Gold"] * 4 + ["High"])

    def test_results_groups_keep_ties_together(self) -> None:
        scores = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 1, "F": 0, "G": 0, "H": 0, "I": 0}
        tiers = {name: tier for name, _, _, tier in self.tiers(scores)}
        self.assertEqual([tiers[n] for n in "DEFGHI"], ["High"] * 2 + ["Mid"] * 4)

    def test_results_without_players(self) -> None:
        self.assertEqual(self.board.results({}).players, {})
