"""A small quiz for the model tests: 3 podium tiers, 3 groups, 4 questions (scores 0–4)."""

from quiz_natale.model.answer import Answer
from quiz_natale.model.category import Category
from quiz_natale.model.question import Question


def _tier(name: str) -> type[Category]:
    return type(
        name,
        (Category,),
        {
            "name": name,
            "description": name.lower(),
            "emoji": name,
            "palette": {"k": "#000"},
            "avatar": ("k.", ".k"),
        },
    )


GOLD, SILVER, BRONZE = _tier("Gold"), _tier("Silver"), _tier("Bronze")
HIGH, MID, LOW = _tier("High"), _tier("Mid"), _tier("Low")


class First(Question):
    text = "first"
    image = "first.svg"
    caption = "the first image"
    answers = (
        Answer("wrong"),
        Answer("right", correct=True, image="b.svg"),
        Answer("also wrong"),
    )
    source = "a paper"


class Second(Question):
    text = "second"
    answers = (Answer("Vero", correct=True), Answer("Falso"))
    source = "another paper"


class Third(Question):
    text = "third"
    answers = (Answer("a", correct=True), Answer("b"))
    source = "a post"


class Fourth(Question):
    text = "fourth"
    answers = (Answer("a"), Answer("b"), Answer("c"), Answer("d", correct=True))
    source = "a book"


CATEGORIES: tuple[type[Category], ...] = (GOLD, SILVER, BRONZE, HIGH, MID, LOW)
QUESTIONS: tuple[type[Question], ...] = (First, Second, Third, Fourth)
RIGHT = [1, 0, 0, 3]  # the correct answer of each question
WRONG = [0, 1, 1, 0]


def answers_scoring(score: int) -> dict[int, int]:
    """Answers to every question, the first `score` of them right."""
    return {q: RIGHT[q] if q < score else WRONG[q] for q in range(len(QUESTIONS))}
