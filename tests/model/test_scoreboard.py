import unittest
from fractions import Fraction

from sample_quiz import CATEGORIES, QUESTIONS, A, B, C

from quiz_natale.model.answer import Answer
from quiz_natale.model.question import Question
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
        self.assertEqual((result.rank, result.members, result.gap), (1, 1, 80))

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

    def test_shares_are_exact_fractions_of_the_maximum(self) -> None:
        self.assertEqual(
            self.board.shares({"A": 5, "B": 1, "C": 0}),
            {"A": Fraction(1), "B": Fraction(1, 5), "C": Fraction(0)},
        )

    def test_shares_zero_when_a_category_cannot_score(self) -> None:
        board = Scoreboard((Uneven,), CATEGORIES)
        self.assertEqual(board.shares({"A": 0, "B": 0, "C": 0})["C"], Fraction(0))

    def test_results_assign_by_share_not_raw_points(self) -> None:
        # A can reach 3, B only 1: 2 points in A (67%) lose to 1 point in B (100%).
        results = Scoreboard((Uneven,), CATEGORIES).results({"Ann": {0: 1}})
        player = results.players["Ann"]
        self.assertEqual(player.scores, {"A": 2, "B": 1, "C": 0})
        self.assertEqual(player.category, "B")
        self.assertEqual(player.ratings, {"A": 67, "B": 100, "C": 0})
        self.assertEqual(player.gap, 33)

    def test_results_fill_seats_from_the_most_affine(self) -> None:
        # A has one seat: Top takes it; Mid (B and C at 40%) is placed before Low (all 0%).
        board = Scoreboard(QUESTIONS, (OneSeatA, B, C))
        results = board.results({"Top": {0: 0, 1: 0}, "Low": {0: 0}, "Mid": {0: 0, 1: 1}})
        self.assertEqual(results.categories, {"A": ["Top"], "B": ["Mid"], "C": ["Low"]})
        self.assertEqual(results.players["Low"].gap, -60)  # placed below its best rating

    def test_results_overflow_when_every_seat_is_taken(self) -> None:
        board = Scoreboard(QUESTIONS, (OneSeatA, OneSeatB, OneSeatC))
        results = board.results({"a": {}, "b": {}, "c": {}, "d": {}})
        self.assertEqual(results.categories, {"A": ["a", "d"], "B": ["b"], "C": ["c"]})


class OneSeatA(A):
    seats = 1


class OneSeatB(B):
    seats = 1


class OneSeatC(C):
    seats = 1


class Uneven(Question):
    text = "uneven"
    answers = (
        Answer("all A", {A: 3, B: 0, C: 0}),
        Answer("some of both", {A: 2, B: 1, C: 0}),
    )
