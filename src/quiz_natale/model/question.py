from typing import Any, ClassVar

from quiz_natale.model.answer import Answer


class Question:
    """A question. Declare one subclass per question in `content/questions.py`."""

    text: ClassVar[str]
    image: ClassVar[str | None] = None
    answers: ClassVar[tuple[Answer, ...]]

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The question as the pages draw it."""
        return {
            "text": cls.text,
            "image": cls.image,
            "answers": [answer.describe() for answer in cls.answers],
        }
