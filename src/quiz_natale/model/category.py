from typing import Any, ClassVar


class Category:
    """A tier players end up in (`SPECS.md` §4–5). Declare one subclass per tier in
    `content/categories.py`: the podium places first, then the groups after the podium.

    `avatar` is the name of an SVG file in `static/img/tiers/`.
    """

    name: ClassVar[str]
    description: ClassVar[str]
    emoji: ClassVar[str]
    avatar: ClassVar[str]

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The tier as the pages draw it."""
        return {
            "name": cls.name,
            "description": cls.description,
            "emoji": cls.emoji,
            "avatar": cls.avatar,
        }
