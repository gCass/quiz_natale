from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from quiz_natale.model.category import Category


@dataclass(frozen=True)
class Answer:
    """One answer to a question: the points it gives to every category (0–3)."""

    text: str
    points: Mapping[type[Category], int]
    image: str | None = None

    def describe(self) -> dict[str, Any]:
        """The answer as the pages draw it (the points stay on the server)."""
        return {"text": self.text, "image": self.image}
