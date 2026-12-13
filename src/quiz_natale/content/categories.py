"""The categories of the trip with friends (`game-settings/carbo-viaggio`). `seats` = how many
gifts the category has; `CATEGORIES` sets the order on screen.

Avatars are 16×16 pixel art: one character per pixel, `.` is transparent, every other
character must be in the palette.
"""

from quiz_natale.model.category import Category

INK = "#2b2522"
RICE = "#fbf7ee"
RED = "#c8372d"
PINK = "#f0a5a0"
GOLD = "#d9a82e"
MATCHA = "#7f9f5f"
CLAY = "#8a5a3c"
GLAZE = "#5b7fa6"
GREY = "#cfc7b8"
STEAM = "#d8d2c6"
LEATHER = "#a0603a"


class Tea(Category):
    name = "Maestro del Tè"
    description = (
        "Trova la bellezza in una crepa e la pace in una tazza. "
        "Gira la ciotola tre volte prima di bere, e ti guarda male se non lo fai anche tu."
    )
    emoji = "🍵"
    seats = 3  # 3 ceramiche di Tokyo
    palette = {"k": INK, "g": MATCHA, "b": CLAY, "e": GLAZE, "s": STEAM}
    avatar = (
        "................",
        "................",
        "....s..s..s.....",
        ".....s..s..s....",
        "....s..s..s.....",
        "................",
        ".kkkkkkkkkkkkkk.",
        "kggggggggggggggk",
        "kbbbbbbbbbbbbbbk",
        "kbebbbbbbbebbbbk",
        ".kebbbbbbbebbbk.",
        ".kbbbbbbbbbbbbk.",
        "..kbbbbbbbbbbk..",
        "...kkbbbbbbkk...",
        ".....kkkkkk.....",
        "......kkkk......",
    )


class Collector(Category):
    name = "Acchiappatutto"
    description = (
        "Se esiste in sei colori, li vuole tutti e sei. "
        "Il suo zaino è un raccoglitore con le gambe; al gashapon lo chiamano per nome."
    )
    emoji = "✨"
    seats = 3  # 3 statuette dal Don Quijote
    palette = {"k": INK, "b": "#bfdbe6", "w": RICE, "y": GOLD, "s": GREY, "o": "#e08a3c"}
    avatar = (
        "................",
        ".....kkkkkk.....",
        "...kkbbbbbbkk...",
        "..kbbbbbbbwwbk..",
        ".kbbbbyybbbwbbk.",
        ".kbbbyyyybbbbbk.",
        "kbbbbbyybbbbbbbk",
        "kssssssssssssssk",
        "kooooooooooooook",
        "kooooooooooooook",
        ".kooooooooooook.",
        ".kooooooooooook.",
        "..kooooooooook..",
        "...kkoooooookk..",
        ".....kkkkkk.....",
        "................",
    )


class Otaku(Category):
    name = "Otaku Leggendario"
    description = (
        "Ha un hobby per ogni giorno della settimana e una vetrina per ogni hobby. "
        "Ad Akihabara lo salutano, e lui risponde con la posa giusta."
    )
    emoji = "🎮"
    seats = 2  # Digimon e gashapon di JoJo
    palette = {"k": INK, "s": GREY, "r": RED, "e": GLAZE, "w": RICE}
    avatar = (
        "................",
        "................",
        "................",
        "................",
        "...kkkkkkkkkk...",
        "..kssssssssssk..",
        ".ksskssssssrssk.",
        ".kskkksssserrsk.",
        ".ksskssssssessk.",
        ".ksssssswwssssk.",
        ".kssssssssssssk.",
        ".ksssskkkksssk..",
        "..kssk....ksk...",
        "...kk......k....",
        "................",
        "................",
    )


class Lucky(Category):
    name = "Portafortuna"
    description = (
        "Ottimista a energia solare: si ricarica al sole e si attacca a qualunque frigo. "
        "Ha già dipinto un occhio al daruma; l'altro, quando vince lui."
    )
    emoji = "🍀"
    seats = 3  # daruma solare e 2 calamite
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


class Lost(Category):
    name = "Viaggiatore Caotico"
    description = (
        "Conosciuto come Cic: ha perso il passaporto due volte e il treno tre, "
        "ma è sempre arrivato prima di tutti. Non chiedetegli come."
    )
    emoji = "🧳"
    seats = 2  # foto agli Harry Potter Studios (#1) e wafer di Persona 5 (#2)
    palette = {"k": INK, "n": LEATHER, "y": GOLD, "r": RED, "e": GLAZE, "w": RICE}
    avatar = (
        "................",
        "......kkkk......",
        ".....k....k.....",
        ".....k....k.....",
        "..kkkkkkkkkkkk..",
        "..knnnnnnnnnnk..",
        "..knrrnnnnnnnk..",
        "..knrwrnnneenk..",
        "..knnrnnnneenk..",
        "..kyyyyyyyyyyk..",
        "..knnnnnnnnnnk..",
        "..knnnnwwwnnnk..",
        "..knnnnnnnnnnk..",
        "..kkkkkkkkkkkk..",
        "...kk......kk...",
        "................",
    )


CATEGORIES: tuple[type[Category], ...] = (Tea, Collector, Otaku, Lucky, Lost)
