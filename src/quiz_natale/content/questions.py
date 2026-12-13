"""The questions of the trip with friends, in play order (Tokyo, Osaka, Kyoto, Tokyo). A first
draft: cut, change and add freely (`Lost` = Turista Disperso is the joke category).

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


class SouvenirMancato(Question):
    text = "Il primo giorno trovi il souvenir perfetto. Non lo compri. Poi?"
    answers = (
        Answer("Sicuramente lo troverò dopo", points(Lucky=3)),
        Answer("Mannaggia a chi mi ha detto che altrove si trovava", points(Lost=3)),
        Answer(
            "È l'ultimo giorno e sto tornando a riprenderlo pregando che ci sia. "
            "Sì, l'ho pagato tre volte tanto.",
            points(Collector=3, Lost=1),
        ),
        Answer("Ma quale dopo: l'ho comprato subito, è un pezzo unico", points(Tea=3)),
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


class Dotonbori(Question):
    text = "Prima sera a Osaka, a Dotonbori: granchio gigante, omino che corre, folla. Cosa fai?"
    image = "dotonbori.jpg"
    caption = "Dotonbori, Osaka: canale, insegne al neon e cibo di strada"
    answers = (
        Answer("Mi siedo sul canale a guardare le luci", points(Tea=3)),
        Answer("Takoyaki da ogni banco, per confrontarli", points(Collector=3)),
        Answer("Rifaccio la posa dell'omino che corre per la foto", points(Lost=2, Otaku=1)),
        Answer("Accarezzo i piedi della statuina Billiken per la fortuna", points(Lucky=3)),
    )


class Universal(Question):
    text = "Giornata agli Universal Studios di Osaka. Com'è andata davvero?"
    image = "usj.jpg"
    caption = "Universal Studios Japan, Osaka: il parco dei film, con il mondo di Super Mario"
    answers = (
        Answer(
            "Tre ore di fila per il braccialetto di Mario: ne valeva la pena",
            points(Collector=2, Otaku=2),
        ),
        Answer("Ho chiuso la chiave nell'armadietto dello zaino", points(Lost=3)),
        Answer("Ho vomitato sulla giostra di Super Mario", points(Lost=3)),
        Answer("Churros all'ombra, in pace col mondo", points(Tea=2, Lucky=1)),
    )


class Nara(Question):
    text = "A Nara un cervo ti fa l'inchino: vuole un biscotto. Tu…"
    image = "nara.jpg"
    caption = "Nara: il parco dei cervi liberi, che si inchinano per un biscotto"
    answers = (
        Answer("Mi inchino anch'io, con rispetto", points(Tea=3)),
        Answer("Compro tutti i biscotti del chiosco", points(Collector=2, Lucky=1)),
        Answer("Gli parlo come in un anime", points(Otaku=2, Lost=1)),
        Answer("Un cervo mi mangia la cartina", points(Lost=3)),
    )


class FushimiInari(Question):
    text = "Al Fushimi Inari la salita sotto i portali rossi dura ore. Dove ti fermi?"
    image = "fushimi-inari.jpg"
    caption = "Fushimi Inari, Kyoto: il santuario con migliaia di portali rossi (torii) sul monte"
    answers = (
        Answer("In cima, ovvio: meditazione con vista", points(Tea=3, Lucky=1)),
        Answer("Li conto tutti, voglio il numero esatto", points(Collector=3)),
        Answer("Al primo distributore di bibite, dopo quattro portali", points(Lost=3)),
        Answer("Compro una volpe portafortuna e torno giù", points(Lucky=3)),
    )


class Kimono(Question):
    text = "A Kyoto noleggi un kimono per girare il quartiere di Gion. Com'è andata?"
    image = "gion.jpg"
    caption = "Gion, Kyoto: il quartiere antico delle case da tè, dove si gira in kimono"
    answers = (
        Answer("Elegantissimo, foto da cartolina", points(Tea=3)),
        Answer("Ne ho provati sei prima di scegliere", points(Collector=3)),
        Answer("Vestito come il personaggio di un anime", points(Otaku=3)),
        Answer("L'ho messo al contrario e nessuno me l'ha detto", points(Lost=3)),
    )


class Shinkansen(Question):
    text = "Due ore di treno proiettile da Kyoto a Tokyo. Come le passi?"
    image = "shinkansen.jpg"
    caption = "Shinkansen: il treno proiettile a 300 km/h, con il monte Fuji dal finestrino"
    answers = (
        Answer("Fisso il finestrino aspettando il Fuji", points(Tea=2, Lucky=1)),
        Answer("Compro tre bentō della stazione e li recensisco", points(Collector=3)),
        Answer("Console fino all'arrivo", points(Otaku=3)),
        Answer("Mi addormento e mi risveglio di nuovo a Osaka", points(Lost=3)),
    )


class Asakusa(Question):
    text = "Al tempio di Asakusa peschi il biglietto della fortuna: 'Grande sfortuna'. Tu…"
    image = "asakusa.jpg"
    caption = "Sensō-ji, Asakusa (Tokyo): il tempio dell'omikuji, il biglietto della fortuna"
    answers = (
        Answer("Lo lego al filo con eleganza e accetto il destino", points(Tea=3)),
        Answer("Ne pesco altri finché non esce 'Grande fortuna'", points(Lucky=3)),
        Answer("Lo conservo: è un pezzo raro", points(Collector=3)),
        Answer("Lo leggo al contrario e festeggio", points(Lost=3)),
    )


class PokemonCenter(Question):
    text = "Quanti Pokémon Center sei disposto a visitare in un viaggio?"
    image = "pokemon-center.jpg"
    caption = "Pokémon Center: i negozi ufficiali Pokémon, uno in ogni grande città"
    answers = (
        Answer("Li collezionerò tutti", points(Collector=3, Otaku=1)),
        Answer("Sono ancora svenuto in quello di Tokyo. Help me", points(Lost=3)),
        Answer(
            "Uno, ma ci passo tre ore a scegliere il peluche perfetto", points(Otaku=2, Collector=1)
        ),
        Answer("Nessuno: aspetto fuori, su una panchina, a meditare", points(Tea=2, Lucky=1)),
    )


class DisneySea(Question):
    text = "A Tokyo DisneySea, qual è il tuo momento?"
    image = "disneysea.jpg"
    caption = "Tokyo DisneySea: il parco Disney a tema mare, con un vulcano in mezzo"
    answers = (
        Answer("Gondola al porto, al tramonto", points(Tea=3)),
        Answer("Un secchiello di popcorn per ogni zona del parco", points(Collector=3)),
        Answer("So a memoria le coreografie della parata", points(Otaku=3)),
        Answer(
            "Mi perdo tra la costa araba e il vulcano, e ci passo la giornata",
            points(Lost=2, Lucky=1),
        ),
    )


class GoldenGai(Question):
    text = "Giro di bar nei vicoli di Golden Gai. Alle 4 di mattina ti troviamo…"
    image = "golden-gai.jpg"
    caption = "Golden Gai, Shinjuku (Tokyo): vicoli di minuscoli bar da sei posti"
    answers = (
        Answer("Al terzo sake, a spiegare il wabi-sabi al barista", points(Tea=3)),
        Answer("A collezionare un sottobicchiere per ogni locale", points(Collector=3)),
        Answer("Al karaoke, in giapponese, senza sapere il giapponese", points(Otaku=2, Lost=1)),
        Answer("Addormentato nel minimarket, abbracciato a un onigiri", points(Lost=3)),
    )


class HarryPotter(Question):
    text = "Fuori programma: il volo sbagliato ti porta agli studi di Harry Potter. Prima cosa?"
    image = "hogwarts.jpg"
    caption = "Warner Bros. Studio Tour, Londra: i set veri dei film di Harry Potter"
    answers = (
        Answer("Una foto con una posa da mago molto imbarazzante", points(Lost=3)),
        Answer("Bacchetta, sciarpa, cioccolata: svuoto il negozio", points(Collector=3)),
        Answer("Burrobirra in mano, ammiro i dettagli dei set", points(Tea=2, Otaku=1)),
        Answer("Recito tutti gli incantesimi a memoria", points(Otaku=3)),
    )


QUESTIONS: tuple[type[Question], ...] = (
    Atterraggio,
    Stile,
    Dotonbori,
    Universal,
    DonQuijote,
    Zaino,
    Nara,
    FushimiInari,
    Kimono,
    Monaco,
    Shinkansen,
    Asakusa,
    PokemonCenter,
    Shinjuku,
    DisneySea,
    Karaoke,
    Serata,
    GoldenGai,
    Daruma,
    SouvenirMancato,
    Souvenir,
    Superpotere,
    Partenza,
    HarryPotter,
)
