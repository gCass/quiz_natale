from typing import Any, ClassVar


class Category:
    """A tier players end up in (`SPECS.md` §4–5). Declare one subclass per tier in
    `content/categories.py`: the podium places first, then the groups after the podium.

    `avatar` is pixel art: rows of equal length, one character per pixel; `palette` maps
    each character to a CSS colour, and `.` is a transparent pixel.
    """

    name: ClassVar[str]
    description: ClassVar[str]
    emoji: ClassVar[str]
    avatar: ClassVar[tuple[str, ...]]
    palette: ClassVar[dict[str, str]]

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The tier as the pages draw it."""
        return {
            "name": cls.name,
            "description": cls.description,
            "emoji": cls.emoji,
            "avatar": list(cls.avatar),
            "palette": dict(cls.palette),
        }
