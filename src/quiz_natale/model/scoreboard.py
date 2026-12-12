from collections.abc import Mapping, Sequence
from fractions import Fraction

from quiz_natale.model.category import Category
from quiz_natale.model.player_result import PlayerResult
from quiz_natale.model.question import Question
from quiz_natale.model.results import Results


class Scoreboard:
    """Turns answers into scores, ratings, categories and ranks (`SPECS.md` §5)."""

    def __init__(
        self, questions: Sequence[type[Question]], categories: Sequence[type[Category]]
    ) -> None:
        self.questions = questions
        self.names = [category.name for category in categories]
        self.order = {name: i for i, name in enumerate(self.names)}

    def max_scores(self) -> dict[str, int]:
        """The highest score each category can reach: the best answer of every question."""
        return {
            name: sum(
                max(_points(answer.points, name) for answer in question.answers)
                for question in self.questions
            )
            for name in self.names
        }

    def scores(self, answers: Mapping[int, int]) -> dict[str, int]:
        """A player's score per category, from their answers (question → answer index)."""
        totals = dict.fromkeys(self.names, 0)
        for question_index, answer_index in answers.items():
            answer = self.questions[question_index].answers[answer_index]
            for name in self.names:
                totals[name] += _points(answer.points, name)
        return totals

    def shares(self, scores: Mapping[str, int]) -> dict[str, Fraction]:
        """Each score as an exact share of what the category can reach (0 when it can't)."""
        maxima = self.max_scores()
        return {
            name: Fraction(score, maxima[name]) if maxima[name] else Fraction(0)
            for name, score in scores.items()
        }

    def results(self, answers: Mapping[str, Mapping[int, int]]) -> Results:
        """Everyone's result. `answers` maps each player name to their answers.

        Assignment and ranking use the share of the maximum (the rating before rounding),
        so the category on a card is always the highest axis of its radar (0003 §1).
        """
        scores = {player: self.scores(given) for player, given in answers.items()}
        shares = {player: self.shares(score) for player, score in scores.items()}
        members = self._assign(shares)
        players: dict[str, PlayerResult] = {}
        for category, names in members.items():
            names.sort(
                key=lambda p: (-shares[p][category], -_gap(shares[p], category), p.casefold())
            )
            for rank, player in enumerate(names, start=1):
                ratings = {name: round(100 * share) for name, share in shares[player].items()}
                players[player] = PlayerResult(
                    name=player,
                    scores=scores[player],
                    ratings=ratings,
                    category=category,
                    rank=rank,
                    members=len(names),
                    gap=_gap(ratings, category),
                )
        return Results(players=players, categories=members)

    def _assign(self, shares: Mapping[str, Mapping[str, Fraction]]) -> dict[str, list[str]]:
        """Clear winners first, then tied players by name, to the least crowded tied
        category, then to the one declared first."""
        members: dict[str, list[str]] = {name: [] for name in self.names}
        best = {
            player: [name for name in self.names if share[name] == max(share.values())]
            for player, share in shares.items()
        }
        for player, tops in best.items():
            if len(tops) == 1:
                members[tops[0]].append(player)
        for player in sorted((p for p, tops in best.items() if len(tops) > 1), key=str.casefold):
            target = min(best[player], key=lambda name: (len(members[name]), self.order[name]))
            members[target].append(player)
        return members


def _points(points: Mapping[type[Category], int], name: str) -> int:
    return next((value for category, value in points.items() if category.name == name), 0)


def _gap[T: (int, Fraction)](values: Mapping[str, T], category: str) -> T:
    """How far the player's value in `category` is above their best other category."""
    others = [value for name, value in values.items() if name != category]
    return values[category] - max(others) if others else values[category]
