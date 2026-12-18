from typing import Any, ClassVar

from quiz_natale.model.answer import Answer


class Question:
    """A question. Declare one subclass per question in `content/questions.py`."""

    text: ClassVar[str]
    image: ClassVar[str | None] = None
    caption: ClassVar[str | None] = None  # one line under the image, e.g. what a place is
    answers: ClassVar[tuple[Answer, ...]]
    source: ClassVar[str]  # the paper or post that proves the answer; never shown in game

    @classmethod
    def correct(cls) -> int:
        """The index of the correct answer."""
        return next(i for i, answer in enumerate(cls.answers) if answer.correct)

    @classmethod
    def describe(cls) -> dict[str, Any]:
        """The question as the pages draw it, without the correct answer."""
        return {
            "text": cls.text,
            "image": cls.image,
            "caption": cls.caption,
            "answers": [answer.describe() for answer in cls.answers],
        }
