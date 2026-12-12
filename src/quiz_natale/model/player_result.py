from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PlayerResult:
    """Where one player ended up. Scores and ratings are keyed by category name."""

    name: str
    scores: dict[str, int]
    ratings: dict[str, int]
    category: str
    rank: int
    members: int
    gap: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
