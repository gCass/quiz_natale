import unittest

from sample_quiz import CATEGORIES, QUESTIONS

from quiz_natale.model.quiz import Quiz
from quiz_natale.model.quiz_error import QuizError
from quiz_natale.model.slide import Slide


class TestQuiz(unittest.TestCase):
    def setUp(self) -> None:
        self.quiz = Quiz(QUESTIONS, CATEGORIES)

    def play(self, answers: dict[str, list[int]]) -> None:
        """Join everyone, answer every question, and stop at the start of the reveal."""
        for name in answers:
            self.quiz.join(name, f"t-{name}")
        self.quiz.start()
        for q in range(len(QUESTIONS)):
            for name, picks in answers.items():
                self.quiz.answer(f"t-{name}", q, picks[q])
            self.quiz.advance()  # close
            self.quiz.advance()  # next question, or results

    def test_init_needs_a_question(self) -> None:
        with self.assertRaises(ValueError):
            Quiz((), CATEGORIES)

    def test_join_cleans_the_name(self) -> None:
        player = self.quiz.join("  Ann  Lee ", "t1")
        self.assertEqual((player.name, player.token), ("Ann Lee", "t1"))
        self.assertEqual(list(self.quiz.players), ["Ann Lee"])

    def test_join_refuses_a_bad_name(self) -> None:
        for name in ("", "   ", "x" * 21):
            with self.subTest(name=name), self.assertRaises(QuizError):
                self.quiz.join(name, "t")

    def test_join_refuses_a_taken_name_ignoring_case(self) -> None:
        self.quiz.join("Ann", "t1")
        with self.assertRaisesRegex(QuizError, "Nome già usato"):
            self.quiz.join("ANN", "t2")

    def test_join_allowed_while_questions_run(self) -> None:
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        self.quiz.advance()
        self.quiz.join("Late", "t2")
        self.assertIn("Late", self.quiz.players)

    def test_join_refused_after_the_questions(self) -> None:
        self.play({"Ann": [0, 0]})
        with self.assertRaisesRegex(QuizError, "finita"):
            self.quiz.join("Late", "t2")

    def test_by_token_finds_the_player(self) -> None:
        self.quiz.join("Ann", "t1")
        self.assertEqual(self.quiz.by_token("t1"), self.quiz.players["Ann"])
        self.assertIsNone(self.quiz.by_token("nope"))

    def test_remove_in_the_lobby(self) -> None:
        self.quiz.join("Ann", "t1")
        self.assertEqual(self.quiz.remove("Ann").token, "t1")
        self.assertEqual(self.quiz.players, {})

    def test_remove_refused_outside_the_lobby_or_unknown(self) -> None:
        with self.assertRaises(QuizError):
            self.quiz.remove("Ghost")
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        with self.assertRaises(QuizError):
            self.quiz.remove("Ann")

    def test_start_opens_the_first_question(self) -> None:
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        self.assertEqual((self.quiz.phase, self.quiz.question), ("open", 0))

    def test_start_needs_a_player_and_the_lobby(self) -> None:
        with self.assertRaisesRegex(QuizError, "almeno"):
            self.quiz.start()
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        with self.assertRaises(QuizError):
            self.quiz.start()

    def test_answer_records_and_changes(self) -> None:
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        self.quiz.answer("t1", 0, 2)
        self.quiz.answer("t1", 0, 1)
        self.assertEqual(self.quiz.players["Ann"].answers, {0: 1})

    def test_answer_refused(self) -> None:
        self.quiz.join("Ann", "t1")
        cases = {
            "lobby": ("t1", 0, 0),
            "unknown player": ("nope", 0, 0),
        }
        for case, args in cases.items():
            with self.subTest(case), self.assertRaises(QuizError):
                self.quiz.answer(*args)
        self.quiz.start()
        for case, args in {"other question": ("t1", 1, 0), "bad answer": ("t1", 0, 3)}.items():
            with self.subTest(case), self.assertRaises(QuizError):
                self.quiz.answer(*args)
        self.quiz.advance()
        with self.assertRaisesRegex(QuizError, "chiusa"):
            self.quiz.answer("t1", 0, 0)

    def test_advance_from_the_lobby_starts(self) -> None:
        self.quiz.join("Ann", "t1")
        self.quiz.advance()
        self.assertEqual(self.quiz.phase, "open")

    def test_advance_walks_the_questions(self) -> None:
        self.quiz.join("Ann", "t1")
        self.quiz.start()
        steps = []
        for _ in range(3):
            self.quiz.advance()
            steps.append((self.quiz.phase, self.quiz.question))
        self.assertEqual(steps, [("closed", 0), ("open", 1), ("closed", 1)])

    def test_advance_after_the_last_question_starts_the_reveal(self) -> None:
        # Ann and Bob in A (Bob stronger), Cat in B, nobody in C.
        self.play({"Ann": [0, 1], "Bob": [0, 0], "Cat": [1, 0]})
        self.assertEqual(self.quiz.phase, "reveal")
        assert self.quiz.results is not None
        self.assertEqual(self.quiz.results.categories["A"], ["Bob", "Ann"])
        self.assertEqual(
            self.quiz.slides,
            [
                Slide("category", "A"),
                Slide("player", "A", "Ann"),
                Slide("player", "A", "Bob"),
                Slide("category", "B"),
                Slide("player", "B", "Cat"),
            ],
        )

    def test_advance_moves_the_reveal_then_ends(self) -> None:
        self.play({"Ann": [0, 0]})
        self.quiz.advance()
        self.assertEqual((self.quiz.phase, self.quiz.slide), ("reveal", 1))
        self.quiz.advance()
        self.assertEqual(self.quiz.phase, "summary")
        self.quiz.advance()
        self.assertEqual(self.quiz.phase, "summary")

    def test_new_game_keeps_players_and_clears_answers(self) -> None:
        self.play({"Ann": [0, 0]})
        self.quiz.new_game()
        self.assertEqual(self.quiz.phase, "lobby")
        self.assertEqual(self.quiz.players["Ann"].answers, {})
        self.assertIsNone(self.quiz.results)
        self.assertEqual(self.quiz.slides, [])

    def test_counts_and_missing(self) -> None:
        for name in ("Ann", "Bob", "Cat"):
            self.quiz.join(name, f"t-{name}")
        self.quiz.start()
        self.quiz.answer("t-Ann", 0, 2)
        self.quiz.answer("t-Bob", 0, 2)
        self.assertEqual(self.quiz.counts(), [0, 0, 2])
        self.assertEqual(self.quiz.missing(), ["Cat"])

    def test_revealed_follows_the_slides(self) -> None:
        self.play({"Ann": [0, 1], "Bob": [0, 0]})
        self.assertFalse(self.quiz.revealed("Ann"))  # category slide
        self.quiz.advance()
        self.assertTrue(self.quiz.revealed("Ann"))
        self.assertFalse(self.quiz.revealed("Bob"))
        self.quiz.advance()
        self.quiz.advance()
        self.assertEqual(self.quiz.phase, "summary")
        self.assertTrue(self.quiz.revealed("Bob"))

    def test_revealed_false_before_the_end(self) -> None:
        self.quiz.join("Ann", "t1")
        self.assertFalse(self.quiz.revealed("Ann"))

    def test_report_holds_categories_players_and_questions(self) -> None:
        self.play({"Ann": [0, 0]})
        report = self.quiz.report()
        self.assertEqual(report["categories"][0], {"name": "A", "members": ["Ann"]})
        player = report["players"][0]
        self.assertEqual((player["name"], player["category"], player["rank"]), ("Ann", "A", 1))
        self.assertEqual(player["answers"][1], {"question": "second", "answer": "mostly A"})
        self.assertEqual(
            report["questions"][1], {"text": "second", "answers": ["mostly A", "B and C"]}
        )

    def test_report_needs_results(self) -> None:
        with self.assertRaises(QuizError):
            self.quiz.report()
