"""The tiers players end up in (`SPECS.md` §4–5). The first three are the podium places
(1st, 2nd, 3rd); the others are the groups after the podium, best first. Change names,
texts and avatars freely, keeping that order in `CATEGORIES`.

Avatars are 16×16 pixel art: one character per pixel, `.` is transparent, every other
character must be in the palette. Original robots drawn for this project.
"""

from quiz_natale.model.category import Category

K = "#0b1026"
W = "#f4f8ff"
CYAN = "#3cdcff"
VISOR = "#16204a"
RED = "#e8433a"


class Primo(Category):
    name = "Modello di Frontiera"
    description = "Primo posto: ha risposto come un paper peer-reviewed."
    emoji = "🥇"
    palette = {"k": K, "y": "#f6c431", "o": "#b9801a", "d": VISOR, "c": CYAN, "r": RED, "w": W}
    avatar = (
        "...k....k....k..",
        "..kyk..kyk..kyk.",
        "..kyyk.kyk.kyyk.",
        "..kyyykyrykyyyk.",
        "..kkkkkkkkkkkkk.",
        ".kyyyyyyyyyyyyyk",
        "kyywwyyyyyyyyyok",
        "kyykkkkkkkkkkyok",
        "kyykccdddddcckok",
        "kyykccdddddcckok",
        "kyykkkkkkkkkkyok",
        "kyyyyyyyyyyyyyok",
        "kyyyykkkkkkyyyok",
        ".kyyyyyyyyyyyok.",
        "..kooooooooook..",
        "...kkkkkkkkkk...",
    )


class Secondo(Category):
    name = "Fine-Tuned"
    description = "Secondo posto: specializzato, preciso, a un passo dalla vetta."
    emoji = "🥈"
    palette = {"k": K, "s": "#d7deea", "g": "#8b97ad", "d": VISOR, "c": CYAN, "w": W}
    avatar = (
        "..k..........k..",
        ".kck........kck.",
        "..k..........k..",
        "..k..kkkkkk..k..",
        "..kkkssssssskkk.",
        ".ksssssssssssssk",
        "kssswwsssssssssk",
        "ksskkkkkkkkkksgk",
        "ksskcdcdddcdcsgk",
        "ksskcdcdddcdcsgk",
        "ksskkkkkkkkkksgk",
        "ksssssssssssssgk",
        "ksssskkwwkkssggk",
        ".ksssssssssssgk.",
        "..kggggggggggk..",
        "...kkkkkkkkkk...",
    )


class Terzo(Category):
    name = "Pre-Trained"
    description = "Terzo posto: sa un po' di tutto, e si vede."
    emoji = "🥉"
    palette = {"k": K, "b": "#d98a4e", "n": "#9a5a2c", "d": VISOR, "c": CYAN, "w": W, "r": RED}
    avatar = (
        ".......kk.......",
        "......krrk......",
        "......krrk......",
        ".......kk.......",
        ".......kk.......",
        "...kkkkkkkkkk...",
        "..kbbbbbbbbbbk..",
        ".kbwwbbbbbbbbnk.",
        ".kbkkkkkkkkkbnk.",
        ".kbkcckddkcckbk.",
        ".kbkkkkkkkkkbnk.",
        ".kbbbbbbbbbbbnk.",
        ".kbbbkwkwkwbbnk.",
        "..kbbbbbbbbbnk..",
        "...knnnnnnnnk...",
        "....kkkkkkkk....",
    )


class Addestramento(Category):
    name = "In Addestramento"
    description = "La loss scende: la strada è quella giusta."
    emoji = "🏋️"
    palette = {
        "k": K,
        "b": "#2f7df6",
        "n": "#1a4fb0",
        "d": VISOR,
        "c": CYAN,
        "w": W,
        "y": "#f6c431",
    }
    avatar = (
        "................",
        "......kkkk......",
        ".....kyyyyk.....",
        "......kkkk......",
        ".......kk.......",
        "..kkkkkkkkkkkk..",
        "..kbbbbbbbbbbk..",
        "kkkbwbbbbbbbbkkk",
        "kckbkkkkkkkkbkck",
        "kckbkcckkcckbkck",
        "kkkbkkkkkkkkbkkk",
        "..kbbbbbbbbbnk..",
        "..kbbkkkkkkbnk..",
        "..kbbbbbbbbbnk..",
        "..knnnnnnnnnnk..",
        "..kkkkkkkkkkkk..",
    )


class Overfitting(Category):
    name = "Overfitting"
    description = "Ha imparato a memoria le risposte sbagliate."
    emoji = "📚"
    palette = {
        "k": K,
        "g": "#5cc45a",
        "e": "#2f8a3c",
        "d": VISOR,
        "w": W,
        "c": CYAN,
        "s": "#c9d1dc",
    }
    avatar = (
        "................",
        "..ks........sk..",
        "..kss......ssk..",
        "...kkkkkkkkkk...",
        "..kggggggggggk..",
        ".kgwgggggggggek.",
        ".kggkkkkkkkkgek.",
        ".kgkcdkggkdckek.",
        ".kggkkkggkkkgek.",
        ".kggggggggggggk.",
        ".kgggkkkkkkggek.",
        ".kgggksksksggek.",
        ".kgggkkkkkkggek.",
        "..keeeeeeeeeek..",
        "...kkkkkkkkkk...",
        "................",
    )


class Allucinazione(Category):
    name = "Allucinazione"
    description = "Risponde con grande sicurezza. A caso."
    emoji = "🌀"
    palette = {"k": K, "p": "#9b5cf6", "q": "#6a35c0", "w": W, "c": CYAN, "m": "#f45cb4"}
    avatar = (
        "......kkk.......",
        ".....kmmk.......",
        "......kk........",
        ".....kkkkkk.....",
        "...kkppppppkk...",
        "..kppppppppppk..",
        ".kpwppppppppppk.",
        ".kpkkkkpkkkkpqk.",
        ".kpkwckpkwckpqk.",
        ".kpkckkpkckkpqk.",
        ".kpkkkkpkkkkpqk.",
        ".kppppppppppppk.",
        "..kpppkmmkppqk..",
        "...kqqqqqqqqk...",
        "....kkkkkkkk....",
        "................",
    )


CATEGORIES: tuple[type[Category], ...] = (
    Primo,
    Secondo,
    Terzo,
    Addestramento,
    Overfitting,
    Allucinazione,
)
