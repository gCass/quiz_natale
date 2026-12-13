"""The questions of the trip with friends, in play order. A first draft: cut, change and add
freely (`Lost` = Turista Disperso is the joke category; add its own questions too).

Each answer gives 0–3 points per category. `points(Tea=3, Lucky=1)` sets the named
categories (by class name) and gives 0 to the others. Images are file names in
`static/img/`.
"""

from quiz_natale.content.categories import CATEGORIES
from quiz_natale.model.answer import Answer
from quiz_natale.model.category import Category
from quiz_natale.model.question import Question


def points(**given: int) -> dict[type[Category], int]:
    """Points for every category, 0 where not given. A misspelt name fails at import."""
    unknown = set(given) - {c.__name__ for c in CATEGORIES}
    if unknown:
        raise ValueError(f"unknown categories: {sorted(unknown)}")
    return {c: given.get(c.__name__, 0) for c in CATEGORIES}


class Atterraggio(Question):
    text = "Atterri a Narita dopo 14 ore di volo. Prima cosa che fai?"
    image = "fuji.svg"
    answers = (
        Answer("Compro un set da tè già in aeroporto", points(Tea=3, Lucky=1)),
        Answer("Cerco il negozio di carte collezionabili più vicino", points(Collector=3, Otaku=1)),
        Answer("Controllo se stasera c'è un evento ad Akihabara", points(Otaku=3, Collector=1)),
        Answer("Chiedo dov'è il binario 9¾", points(Lost=3)),
    )


class DonQuijote(Question):
    text = "Hai 5.000 yen da spendere al Don Quijote. Esci con…"
    answers = (
        Answer("Un sacchetto di statuette, una per ogni tipo", points(Collector=3)),
        Answer("Un kit di modellismo da montare in 40 ore", points(Otaku=3, Collector=1)),
        Answer("Amuleti, gatti portafortuna e calamite per tutto il frigo", points(Lucky=3)),
        Answer("Un costume da mascotte, e nessuna idea del perché", points(Lost=3, Lucky=1)),
    )


class Stile(Question):
    text = "Il tuo stile di viaggio?"
    answers = (
        Answer("Lento, silenzioso, contemplativo", points(Tea=3, Lucky=1)),
        Answer("Checklist alla mano: devo trovarli tutti", points(Collector=3, Otaku=1)),
        Answer("Solo posti visti negli anime", points(Otaku=3)),
        Answer("Seguo chi sembra sapere dove va", points(Lost=2, Lucky=1)),
    )


class Monaco(Question):
    text = "Un monaco ti offre una ciotola di tè. Tu…"
    image = "matcha.svg"
    answers = (
        Answer("Ne ammiro le imperfezioni per dieci minuti", points(Tea=3)),
        Answer("Chiedo se esiste anche nella versione dorata", points(Collector=3, Lost=1)),
        Answer("Gli chiedo da che anime è uscito", points(Otaku=2, Lost=1)),
        Answer("Esprimo un desiderio e la bevo tutta d'un fiato", points(Lucky=3)),
    )


class Zaino(Question):
    text = "Nel tuo zaino non manca mai…"
    answers = (
        Answer("Un panno per lucidare le cose belle", points(Tea=2, Lucky=1)),
        Answer("Un raccoglitore con le bustine protettive", points(Collector=3, Otaku=1)),
        Answer("Le batterie di ricambio della console portatile", points(Otaku=3)),
        Answer("Un portafortuna per ogni evenienza", points(Lucky=3)),
    )


class Karaoke(Question):
    text = "Al karaoke scegli…"
    answers = (
        Answer("Una ballata enka struggente", points(Tea=3)),
        Answer("La sigla di un cartone di quando eri piccolo", points(Collector=3, Otaku=1)),
        Answer("Un'opening che conosci solo tu, in giapponese", points(Otaku=3)),
        Answer("Una canzone a caso, ma con tutto il cuore", points(Lost=3, Lucky=1)),
    )


class Shinjuku(Question):
    text = "Ti perdi alla stazione di Shinjuku. Come ne esci?"
    answers = (
        Answer("Non mi perdo: è il viaggio che trova me", points(Tea=2, Lucky=2)),
        Answer("Seguo le insegne della sala giochi più grande", points(Collector=2, Otaku=2)),
        Answer("Apro la mappa al contrario e cammino verso Londra", points(Lost=3)),
        Answer("Lancio una moneta e mi fido", points(Lucky=3)),
    )


class Souvenir(Question):
    text = "Il souvenir perfetto è…"
    answers = (
        Answer("Un oggetto fatto a mano, unico, un po' storto", points(Tea=3)),
        Answer("Il pezzo raro che manca alla collezione", points(Collector=3, Otaku=1)),
        Answer("Qualcosa del mio hobby, con la scatola intatta", points(Otaku=3, Collector=1)),
        Answer("Una foto di me davanti a qualcosa che non c'entra niente", points(Lost=3)),
    )


class Daruma(Question):
    text = "Un daruma ti fissa con un occhio solo. Tu…"
    answers = (
        Answer("Gli dipingerò l'altro occhio quando realizzo il mio sogno", points(Lucky=3)),
        Answer("Lo metto in vetrina accanto agli altri sei", points(Collector=2, Tea=1)),
        Answer("Gli trovo un angolo zen sulla mensola", points(Tea=2, Lucky=1)),
        Answer("Gli faccio l'occhiolino anch'io", points(Lost=3)),
    )


class Serata(Question):
    text = "Serata libera a Tokyo. Dove ti troviamo?"
    image = "torii.svg"
    answers = (
        Answer("Cerimonia del tè e giardino illuminato", points(Tea=3)),
        Answer("Torneo in sala giochi fino alla chiusura", points(Otaku=3, Collector=1)),
        Answer("A caccia di distributori di gashapon", points(Collector=3, Lost=1)),
        Answer("Già a letto in un capsule hotel alle 20:30", points(Lost=2, Lucky=1)),
    )


class Superpotere(Question):
    text = "Che superpotere vorresti in Giappone?"
    answers = (
        Answer("Vedere la bellezza in ogni crepa", points(Tea=3)),
        Answer("Vincere sempre al gashapon", points(Collector=3, Lucky=1)),
        Answer("Leggere i manga in giapponese al volo", points(Otaku=3)),
        Answer("Avere sempre il vento a favore", points(Lucky=3)),
    )


class Partenza(Question):
    text = "Ultimo giorno, il volo è alle 10. Tu…"
    answers = (
        Answer("Ultimo giro in una bottega di ceramiche", points(Tea=3)),
        Answer("Corro a prendere l'ultima statuetta che mi manca", points(Collector=3)),
        Answer('Passo dal negozio di hobby "solo a guardare"', points(Otaku=3)),
        Answer("Sbaglio aeroporto e salgo sul volo per Londra", points(Lost=3)),
    )


QUESTIONS: tuple[type[Question], ...] = (
    Atterraggio,
    DonQuijote,
    Stile,
    Monaco,
    Zaino,
    Karaoke,
    Shinjuku,
    Souvenir,
    Daruma,
    Serata,
    Superpotere,
    Partenza,
)
