from dataclasses import dataclass
from typing import Any

from quiz_natale.model.types import SlideKind


@dataclass(frozen=True)
class Slide:
    """One screen of the reveal: a category, or one of its members."""

    kind: SlideKind
    category: str
    player: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {"kind": self.kind, "category": self.category, "player": self.player}
