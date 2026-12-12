from dataclasses import dataclass, field

MAX_NAME = 20


@dataclass
class Player:
    """A player: name, reconnect token and answers (question index → answer index)."""

    name: str
    token: str
    answers: dict[int, int] = field(default_factory=dict)

    @staticmethod
    def clean_name(name: str) -> str:
        """The name as stored: trimmed, inner whitespace collapsed."""
        return " ".join(name.split())
