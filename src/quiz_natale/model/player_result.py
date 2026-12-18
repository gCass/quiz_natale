from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PlayerResult:
    """Where one player ended up: correct answers, leaderboard position and tier name."""

    name: str
    score: int
    position: int
    category: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
