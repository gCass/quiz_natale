from typing import Any, ClassVar


class Category:
    """A category players are sorted into. Declare one subclass per category in
    `content/categories.py`.

    `avatar` is pixel art: rows of equal length, one character per pixel; `palette` maps
    each character to a CSS colour, and `.` is a transparent pixel. `seats` caps how many
    players the category takes (one per gift); `None` means no limit.
    """

    name: ClassVar[str]
    description: ClassVar[str]
    emoji: ClassVar[str]
    avatar: ClassVar[tuple[str, ...]]
    palette: ClassVar[dict[str, str]]
    seats: ClassVar[int | None] = None

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The category as the pages draw it."""
        return {
            "name": cls.name,
            "description": cls.description,
            "emoji": cls.emoji,
            "avatar": list(cls.avatar),
            "palette": dict(cls.palette),
            "seats": cls.seats,
        }
