from collections.abc import Sequence
from typing import Any

from quiz_natale.model.category import Category
from quiz_natale.model.player import MAX_NAME, Player
from quiz_natale.model.question import Question
from quiz_natale.model.quiz_error import QuizError
from quiz_natale.model.results import Results
from quiz_natale.model.scoreboard import Scoreboard
from quiz_natale.model.slide import Slide
from quiz_natale.model.types import Phase


class Quiz:
    """One game, from the lobby to the summary (`SPECS.md` §2–3). Pure: callers send the
    whole state to the screens after every change."""

    def __init__(
        self, questions: Sequence[type[Question]], categories: Sequence[type[Category]]
    ) -> None:
        if not questions:
            raise ValueError("a quiz needs at least one question")
        self.questions = questions
        self.categories = categories
        self.scoreboard = Scoreboard(questions, categories)
        self.players: dict[str, Player] = {}  # by name, in join order
        self.phase: Phase = "lobby"
        self.question = 0
        self.results: Results | None = None
        self.slides: list[Slide] = []
        self.slide = 0

    # Players

    def join(self, name: str, token: str) -> Player:
        """Add a player. Refused for a bad or taken name, and once the questions are over."""
        if self.phase in ("reveal", "summary"):
            raise QuizError("La partita è finita, aspetta la prossima")
        name = Player.clean_name(name)
        if not 1 <= len(name) <= MAX_NAME:
            raise QuizError(f"Il nome deve avere da 1 a {MAX_NAME} caratteri")
        if any(p.casefold() == name.casefold() for p in self.players):
            raise QuizError("Nome già usato")
        player = Player(name=name, token=token)
        self.players[name] = player
        return player

    def by_token(self, token: str) -> Player | None:
        return next((p for p in self.players.values() if p.token == token), None)

    def remove(self, name: str) -> Player:
        """Remove a player, in the lobby only."""
        if self.phase != "lobby":
            raise QuizError("Si possono togliere giocatori solo nella lobby")
        if name not in self.players:
            raise QuizError("Giocatore sconosciuto")
        return self.players.pop(name)

    # Flow

    def start(self) -> None:
        if self.phase != "lobby":
            raise QuizError("La partita è già iniziata")
        if not self.players:
            raise QuizError("Serve almeno un giocatore")
        self.phase = "open"
        self.question = 0

    def answer(self, token: str, question: int, answer: int) -> None:
        """Record or change a player's answer to the open question."""
        player = self.by_token(token)
        if player is None:
            raise QuizError("Giocatore sconosciuto")
        if self.phase != "open" or question != self.question:
            raise QuizError("La domanda è chiusa")
        if not 0 <= answer < len(self.questions[question].answers):
            raise QuizError("Risposta sconosciuta")
        player.answers[question] = answer

    def advance(self) -> None:
        """The host's **Avanti**: close the question, open the next one, start or move the
        reveal, and end on the summary."""
        if self.phase == "lobby":
            self.start()
            return
        if self.phase == "open":
            self.phase = "closed"
            return
        if self.phase == "closed" and self.question + 1 < len(self.questions):
            self.question += 1
            self.phase = "open"
            return
        if self.phase == "closed":
            self._finish()
            return
        if self.phase == "reveal" and self.slide + 1 < len(self.slides):
            self.slide += 1
            return
        self.phase = "summary"

    def new_game(self) -> None:
        """Back to the lobby with the same players and no answers."""
        for player in self.players.values():
            player.answers.clear()
        self.phase = "lobby"
        self.question = 0
        self.results = None
        self.slides = []
        self.slide = 0

    def _finish(self) -> None:
        results = self.scoreboard.results(
            {name: player.answers for name, player in self.players.items()}
        )
        self.results = results
        self.slides = []
        for category in self.categories:
            members = results.categories[category.name]
            if not members:
                continue
            self.slides.append(Slide("category", category.name))
            self.slides.extend(Slide("player", category.name, p) for p in reversed(members))
        self.slide = 0
        self.phase = "reveal" if self.slides else "summary"

    # Reading

    def counts(self) -> list[int]:
        """How many players picked each answer of the current question."""
        counts = [0] * len(self.questions[self.question].answers)
        for player in self.players.values():
            if self.question in player.answers:
                counts[player.answers[self.question]] += 1
        return counts

    def missing(self) -> list[str]:
        """Players who have not answered the current question."""
        return [name for name, p in self.players.items() if self.question not in p.answers]

    def revealed(self, name: str) -> bool:
        """Whether the TV has already shown this player's card."""
        if self.phase == "summary":
            return self.results is not None and name in self.results.players
        if self.phase != "reveal":
            return False
        return any(s.player == name for s in self.slides[: self.slide + 1])

    def report(self) -> dict[str, Any]:
        """The results file (`SPECS.md` §5): categories, players and questions."""
        if self.results is None:
            raise QuizError("Nessun risultato")
        players = []
        for name, player in self.players.items():
            answers = [
                {
                    "question": self.questions[q].text,
                    "answer": self.questions[q].answers[a].text,
                }
                for q, a in sorted(player.answers.items())
            ]
            players.append({**self.results.players[name].to_dict(), "answers": answers})
        return {
            "categories": [
                {"name": c.name, "members": self.results.categories[c.name]}
                for c in self.categories
            ],
            "players": players,
            "questions": [
                {"text": q.text, "answers": [a.text for a in q.answers]} for q in self.questions
            ],
        }
