"""A small quiz for the model tests: three categories, two questions."""

from quiz_natale.model.answer import Answer
from quiz_natale.model.category import Category
from quiz_natale.model.question import Question


class A(Category):
    name = "A"
    description = "a"
    emoji = "a"
    palette = {"k": "#000"}
    avatar = ("k.", ".k")


class B(Category):
    name = "B"
    description = "b"
    emoji = "b"
    palette = {"k": "#000"}
    avatar = ("k.", ".k")


class C(Category):
    name = "C"
    description = "c"
    emoji = "c"
    palette = {"k": "#000"}
    avatar = ("k.", ".k")


class First(Question):
    text = "first"
    image = "first.svg"
    caption = "the first image"
    answers = (
        Answer("to A", {A: 3, B: 0, C: 0}),
        Answer("to B", {A: 0, B: 3, C: 0}, image="b.svg"),
        Answer("to C", {A: 0, B: 0, C: 3}),
    )


class Second(Question):
    text = "second"
    answers = (
        Answer("mostly A", {A: 2, B: 1, C: 0}),
        Answer("B and C", {A: 0, B: 2, C: 2}),
    )


CATEGORIES: tuple[type[Category], ...] = (A, B, C)
QUESTIONS: tuple[type[Question], ...] = (First, Second)
