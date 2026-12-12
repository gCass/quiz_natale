import unittest

from sample_quiz import CATEGORIES, QUESTIONS

from quiz_natale.model.scoreboard import Scoreboard


class TestScoreboard(unittest.TestCase):
    def setUp(self) -> None:
        self.board = Scoreboard(QUESTIONS, CATEGORIES)

    def test_max_scores_sums_the_best_answer_of_each_question(self) -> None:
        self.assertEqual(self.board.max_scores(), {"A": 5, "B": 5, "C": 5})

    def test_scores_sums_the_chosen_answers(self) -> None:
        self.assertEqual(self.board.scores({0: 0, 1: 0}), {"A": 5, "B": 1, "C": 0})

    def test_scores_with_no_answers(self) -> None:
        self.assertEqual(self.board.scores({}), {"A": 0, "B": 0, "C": 0})

    def test_results_clear_winner_and_ratings(self) -> None:
        result = self.board.results({"Ann": {0: 0, 1: 0}}).players["Ann"]
        self.assertEqual(result.category, "A")
        self.assertEqual(result.ratings, {"A": 100, "B": 20, "C": 0})
        self.assertEqual((result.rank, result.members, result.gap), (1, 1, 4))

    def test_results_ties_go_to_the_least_crowded_category(self) -> None:
        # Cat is clearly B; Amy and Bob tie between B and C and are placed by name.
        results = self.board.results({"Cat": {0: 1}, "bob": {1: 1}, "Amy": {1: 1}})
        self.assertEqual(results.players["Amy"].category, "C")
        self.assertEqual(results.players["bob"].category, "B")

    def test_results_tie_on_crowding_goes_to_the_first_declared(self) -> None:
        results = self.board.results({"Ann": {1: 1}})
        self.assertEqual(results.players["Ann"].category, "B")

    def test_results_no_answers_spread_over_the_categories(self) -> None:
        results = self.board.results({"a": {}, "b": {}, "c": {}, "d": {}})
        self.assertEqual(results.categories, {"A": ["a", "d"], "B": ["b"], "C": ["c"]})

    def test_results_rank_by_score_then_gap_then_name(self) -> None:
        results = self.board.results(
            {
                "low gap": {0: 0, 1: 1},  # A3 B2 C2: gap 1
                "top": {0: 0, 1: 0},  # A5: first
                "zed": {0: 0},  # A3 B0 C0: gap 3
                "Ann": {0: 0},  # same as zed, name first
            }
        )
        self.assertEqual(results.categories["A"], ["top", "Ann", "zed", "low gap"])
        self.assertEqual([results.players[p].rank for p in ("top", "low gap")], [1, 4])
        self.assertEqual(results.players["zed"].members, 4)
