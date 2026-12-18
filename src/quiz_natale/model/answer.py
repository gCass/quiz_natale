from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Answer:
    """One answer to a question; exactly one answer per question is `correct`."""

    text: str
    correct: bool = False
    image: str | None = None

    def describe(self) -> dict[str, Any]:
        """The answer as the pages draw it (which one is correct stays on the server)."""
        return {"text": self.text, "image": self.image}
