from dataclasses import dataclass

from quiz_natale.model.player_result import PlayerResult


@dataclass(frozen=True)
class Results:
    """The outcome of a game: each player's result, and each category's members by rank."""

    players: dict[str, PlayerResult]
    categories: dict[str, list[str]]
