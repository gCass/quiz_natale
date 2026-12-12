"""The categories players are sorted into. Placeholders: change names, texts and avatars,
add or remove classes, and keep `CATEGORIES` in the order you want them shown.

Avatars are 16×16 pixel art: one character per pixel, `.` is transparent, every other
character must be in the palette.
"""

from quiz_natale.model.category import Category

INK = "#2b2522"
RICE = "#fbf7ee"
RED = "#c8372d"
PINK = "#f0a5a0"
GOLD = "#d9a82e"
NORI = "#2f4a3a"
ORANGE = "#e08a3c"
GREY = "#cfc7b8"


class W(Category):
    name = "W"
    description = "Segnaposto: viaggia per mangiare, conosce ogni banco del mercato."
    emoji = "🍙"
    palette = {"k": INK, "w": RICE, "p": PINK, "g": NORI, "s": GREY}
    avatar = (
        "................",
        ".......kk.......",
        "......kwwk......",
        ".....kwwwwk.....",
        "....kwwwwwwk....",
        "....kwwwwwwk....",
        "...kwwkwwkwwk...",
        "...kwpwwwwpwk...",
        "..kwwwwkkwwwwk..",
        "..kwwwwwwwwwwk..",
        ".kwwwgggggggwwk.",
        ".kwwggggggggwwk.",
        "kwwwggggggggwwwk",
        "kswwggggggggwwsk",
        ".kkkkkkkkkkkkkk.",
        "................",
    )


class X(Category):
    name = "X"
    description = "Segnaposto: templi all'alba, guida in mano, non perde un santuario."
    emoji = "⛩️"
    palette = {"k": INK, "r": RED, "w": RICE, "y": GOLD}
    avatar = (
        ".....kkkkkk.....",
        "...kkrrrrrrkk...",
        "..krrrrrrrrrrk..",
        ".krrrwwwwwwrrrk.",
        ".krrwwwwwwwwrrk.",
        "krrwkkwwwwkkwrrk",
        "krrwkkwwwwwwwrrk",
        "krrwwwwkkwwwwrrk",
        "krrrwwwwwwwwrrrk",
        "krrrrwwwwwwrrrrk",
        "krryrrrrrrrryrrk",
        "krrryyrrrryyrrrk",
        ".krrrryyyyrrrrk.",
        ".krrrrrrrrrrrrk.",
        "..kkrrrrrrrrkk..",
        "....kkkkkkkk....",
    )


class Y(Category):
    name = "Y"
    description = "Segnaposto: karaoke fino all'alba, ultimo treno sempre perso."
    emoji = "🦊"
    palette = {"k": INK, "w": RICE, "r": RED, "o": ORANGE}
    avatar = (
        "..k..........k..",
        ".kok........kok.",
        ".kook......kook.",
        ".kwrok....korwk.",
        ".kwwrokkkkorwwk.",
        "..kwwwwwwwwwwk..",
        "..kwrrwwwwrrwk..",
        ".kwwwkwwwwkwwwk.",
        ".kwwwkwwwwkwwwk.",
        ".kwwwwwwwwwwwwk.",
        "..kwwwwwwwwwwk..",
        "...kwwwrrwwwk...",
        "....kwwkkwwk....",
        ".....kwwwwk.....",
        "......kwwk......",
        ".......kk.......",
    )


class Z(Category):
    name = "Z"
    description = "Segnaposto: onsen, tè verde e un pisolino sul tatami."
    emoji = "🐱"
    palette = {"k": INK, "w": RICE, "o": ORANGE, "p": PINK, "r": RED, "y": GOLD}
    avatar = (
        "................",
        "..kk........kk..",
        ".kook......kook.",
        ".kwpok....kopwk.",
        ".kwwwkkkkkkwwwk.",
        ".kwwwwwwwwwwwwk.",
        "kwwkkwwwwwwkkwwk",
        "kwwwwwwwwwwwwwwk",
        "kwwwwwwppwwwwwwk",
        "kwwwwwkwwkwwwwwk",
        ".kwwwwwkkwwwwwk.",
        "..kwwwwwwwwwwk..",
        "...krrrrrrrrk...",
        "...kwwwyywwwk...",
        "....kwwwwwwk....",
        ".....kkkkkk.....",
    )


CATEGORIES: tuple[type[Category], ...] = (W, X, Y, Z)
