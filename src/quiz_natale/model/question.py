from typing import Any, ClassVar

from quiz_natale.model.answer import Answer


class Question:
    """A question. Declare one subclass per question in `content/questions.py`."""

    text: ClassVar[str]
    image: ClassVar[str | None] = None
    caption: ClassVar[str | None] = None  # one line under the image, e.g. what a place is
    answers: ClassVar[tuple[Answer, ...]]

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The question as the pages draw it."""
        return {
            "text": cls.text,
            "image": cls.image,
            "caption": cls.caption,
            "answers": [answer.describe() for answer in cls.answers],
        }
