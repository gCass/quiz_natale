from dataclasses import dataclass

from quiz_natale.model.player_result import PlayerResult


@dataclass(frozen=True)
class Results:
    """The outcome of a game: every player's result, in leaderboard order."""

    players: dict[str, PlayerResult]

    def members(self, category: str) -> list[str]:
        """The players in a tier, in leaderboard order."""
        return [name for name, result in self.players.items() if result.category == category]
