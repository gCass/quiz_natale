"""Type aliases shared by the model."""

from typing import Literal

# lobby → open (question shown) → closed (room's answers shown) → … → reveal → summary
Phase = Literal["lobby", "open", "closed", "reveal", "summary"]
SlideKind = Literal["category", "player"]
