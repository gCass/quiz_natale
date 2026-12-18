"""The tiers players end up in (`SPECS.md` §4–5). The first three are the podium places
(1st, 2nd, 3rd); the others are the groups after the podium, best first. Change names,
texts and avatars freely, keeping that order in `CATEGORIES`.

Avatars are SVG files in `static/img/tiers/`: original vector robots drawn for this project.
"""

from quiz_natale.model.category import Category


class Primo(Category):
    name = "Modello di Frontiera"
    description = "Primo posto: ha risposto come un paper peer-reviewed."
    emoji = "🥇"
    avatar = "primo.svg"


class Secondo(Category):
    name = "Fine-Tuned"
    description = "Secondo posto: specializzato, preciso, a un passo dalla vetta."
    emoji = "🥈"
    avatar = "secondo.svg"


class Terzo(Category):
    name = "Pre-Trained"
    description = "Terzo posto: sa un po' di tutto, e si vede."
    emoji = "🥉"
    avatar = "terzo.svg"


class Addestramento(Category):
    name = "In Addestramento"
    description = "La loss scende: la strada è quella giusta."
    emoji = "🏋️"
    avatar = "addestramento.svg"


class Overfitting(Category):
    name = "Overfitting"
    description = "Ha imparato a memoria le risposte sbagliate."
    emoji = "📚"
    avatar = "overfitting.svg"


class Allucinazione(Category):
    name = "Allucinazione"
    description = "Risponde con grande sicurezza. A caso."
    emoji = "🌀"
    avatar = "allucinazione.svg"


CATEGORIES: tuple[type[Category], ...] = (
    Primo,
    Secondo,
    Terzo,
    Addestramento,
    Overfitting,
    Allucinazione,
)
