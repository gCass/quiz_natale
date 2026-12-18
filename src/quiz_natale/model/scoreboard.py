from collections.abc import Mapping, Sequence
from itertools import groupby

from quiz_natale.model.category import Category
from quiz_natale.model.player_result import PlayerResult
from quiz_natale.model.question import Question
from quiz_natale.model.results import Results

PODIUM = 3  # podium places, and the most players on the podium


class Scoreboard:
    """Turns answers into scores, positions and tiers (`SPECS.md` §5).

    The first `PODIUM` categories are the podium places (1st, 2nd, 3rd); the others are
    the groups after the podium, best first.
    """

    def __init__(
        self, questions: Sequence[type[Question]], categories: Sequence[type[Category]]
    ) -> None:
        if len(categories) <= PODIUM:
            raise ValueError(f"needs {PODIUM} podium tiers and at least one group")
        self.questions = questions
        self.podium = [category.name for category in categories[:PODIUM]]
        self.groups = [category.name for category in categories[PODIUM:]]

    def score(self, answers: Mapping[int, int]) -> int:
        """Correct answers among a player's answers (question → answer index)."""
        return sum(self.questions[q].correct() == a for q, a in answers.items())

    def results(self, answers: Mapping[str, Mapping[int, int]]) -> Results:
        """Everyone's result. `answers` maps each player name to their answers.

        Competition ranking, ties never broken (0006 §3). Tied groups join the podium from
        the top while it holds at most `PODIUM` players; the first group always does
        (0006 §4). The rest are split by position into the groups, tied players together.
        """
        scores = {player: self.score(given) for player, given in answers.items()}
        order = sorted(scores, key=lambda p: (-scores[p], p.casefold()))
        ties = [list(group) for _, group in groupby(order, key=lambda p: scores[p])]
        on_podium = 0
        for group in ties:
            if on_podium and on_podium + len(group) > PODIUM:
                break
            on_podium += len(group)
        rest = len(order) - on_podium
        players: dict[str, PlayerResult] = {}
        position = 1
        for group in ties:
            category = (
                self.podium[position - 1]
                if position <= on_podium
                else self.groups[len(self.groups) * (position - 1 - on_podium) // rest]
            )
            for name in group:
                players[name] = PlayerResult(name, scores[name], position, category)
            position += len(group)
        return Results(players)
