"""The questions of the trip with friends, in play order (Tokyo, Osaka, Kyoto, Tokyo). A first
draft: cut, change and add freely (`Lost` = Viaggiatore Caotico is the joke category).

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
    image = "narita.jpg"
    caption = "Aeroporto di Narita, Tokyo: la porta d'ingresso del Giappone"
    answers = (
        Answer("Compro un set da tè già in aeroporto", points(Tea=3, Lucky=1)),
        Answer("Cerco il negozio di carte collezionabili più vicino", points(Collector=3, Otaku=1)),
        Answer("Controllo se stasera c'è un evento ad Akihabara", points(Otaku=3, Collector=1)),
        Answer("Perdo il passaporto prima ancora di scendere dall'aereo", points(Lost=3)),
    )


class DonQuijote(Question):
    text = "Hai 5.000 yen da spendere al Don Quijote. Con cosa esci?"
    image = "don-quijote.jpg"
    caption = "Don Quijote: megastore aperto fino a notte fonda, dove si trova di tutto"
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
        Answer("Seguo chi sembra sapere dove va", points(Lucky=2, Lost=1)),
    )


class Monaco(Question):
    text = "In un tempio, un monaco ti offre una ciotola di tè. Tu…"
    image = "monaco.jpg"
    caption = "Tempio Kiyomizu-dera, Kyoto: i monaci al grande campanile"
    answers = (
        Answer("Ne ammiro le imperfezioni per dieci minuti", points(Tea=3)),
        Answer("Chiedo se esiste anche nella versione dorata", points(Collector=3, Lost=1)),
        Answer("Gli chiedo da che anime è uscito", points(Otaku=2, Lost=1)),
        Answer("Esprimo un desiderio e la bevo tutta d'un fiato", points(Lucky=3)),
    )


class Karaoke(Question):
    text = "Al karaoke scegli…"
    image = "karaoke.jpg"
    caption = "Karaoke box: stanzette private dove si canta con gli amici, a ore"
    answers = (
        Answer("Una ballata enka struggente", points(Tea=3)),
        Answer("La sigla di un cartone di quando eri piccolo", points(Collector=3, Otaku=1)),
        Answer("Un'opening che conosci solo tu, in giapponese", points(Otaku=3)),
        Answer("Una canzone a caso, ma con tutto il cuore", points(Lucky=3, Lost=1)),
    )


class Shinjuku(Question):
    text = "Ti perdi nella stazione di Shinjuku: 200 uscite, milioni di persone. Come ne esci?"
    image = "shinjuku.jpg"
    caption = "Stazione di Shinjuku, Tokyo: la più trafficata del mondo, una città sotto terra"
    answers = (
        Answer("Non mi perdo: è il viaggio che trova me", points(Tea=2, Lucky=2)),
        Answer("Seguo le insegne della sala giochi più grande", points(Collector=2, Otaku=2)),
        Answer("Seguo un signore in giacca per 40 minuti: era il suo ufficio", points(Lost=3)),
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
        Answer("Il mio bellissimo nuovo BlackWarGreymon", points(Lost=3)),
        Answer("Un portafortuna del tempio: un anno intero di fortuna garantita", points(Lucky=3)),
    )


class Serata(Question):
    text = "Serata libera a Tokyo, nessun programma. Come finisce?"
    image = "shibuya.jpg"
    caption = "Shibuya, Tokyo: l'incrocio più affollato del mondo, e le notti più lunghe"
    answers = (
        Answer("Tre Strong Zero dal konbini e mi sveglio a Yokohama", points(Lost=3)),
        Answer("Sfido un dodicenne in sala giochi: perdo 4.000 yen e la dignità", points(Otaku=3)),
        Answer(
            "Svuoto una fila di gashapon finché il commesso non mi porta una sedia",
            points(Collector=3),
        ),
        Answer(
            "Chiedo a Gemini un bar e finisco in un bar minuscolo sottoterra. "
            "Mi cago sotto, ma finisce tutto bene perché lì è normale",
            points(Lost=2, Lucky=1),
        ),
    )


class Partenza(Question):
    text = "Ultimo giorno, il volo è alle 10. Alle 9 sei…"
    answers = (
        Answer("In una bottega di ceramiche, a contrattare in italiano", points(Tea=2, Lost=1)),
        Answer(
            "Seduto sulla valigia per chiuderla: dentro ci sono 14 statuette", points(Collector=3)
        ),
        Answer('Al negozio di hobby "solo a guardare", con tre buste in mano', points(Otaku=3)),
        Answer("In hotel, a cercare il passaporto nel frigobar", points(Lost=3)),
    )


class Dotonbori(Question):
    text = "Prima sera a Osaka, nella via delle insegne al neon. Cosa fai?"
    image = "dotonbori.jpg"
    caption = "Dotonbori, Osaka: canale, insegne al neon e cibo di strada"
    answers = (
        Answer("Mi siedo sul canale a guardare le luci", points(Tea=3)),
        Answer(
            "Assaggio le polpette di polpo da ogni banco, per confrontarle", points(Collector=3)
        ),
        Answer(
            "Mi faccio una foto con il granchio gigante meccanico sopra un ristorante",
            points(Lost=2, Otaku=1),
        ),
        Answer("Accarezzo i piedi di una statuina portafortuna, come fanno tutti", points(Lucky=3)),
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
        Answer(
            "Ho chiuso la chiave nell'armadietto dello zaino e ho chiesto aiuto a un dipendente, "
            "a gesti, perché non parlo inglese",
            points(Lost=3, Lucky=1),
        ),
        Answer("Ho vomitato sulla giostra di Super Mario", points(Lost=3)),
        Answer("Churros all'ombra, in pace col mondo", points(Tea=2, Lucky=1)),
    )


class Nara(Question):
    text = "A Nara un cervo ti fa l'inchino: vuole un biscotto. Tu…"
    image = "nara.jpg"
    caption = "Nara: il parco dei cervi liberi, che si inchinano per un biscotto"
    answers = (
        Answer("Mi inchino anch'io, con rispetto", points(Tea=3)),
        Answer(
            "Compro tutti i biscotti del chiosco e scappo inseguito dall'armata di cervi",
            points(Collector=2, Lost=1),
        ),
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
    text = "A Kyoto noleggi un kimono e giri Gion fino alla pagoda Yasaka. Com'è andata?"
    image = "yasaka.jpg"
    caption = "Gion, Kyoto: kimono, case da tè e la pagoda Yasaka in fondo alla salita"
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
        Answer("Guardo fuori: il Fuji si scopre proprio quando passo io", points(Lucky=3, Tea=1)),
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
        Answer(
            "Mi metto a cercare nella parte di Venezia tutti i nomi spagnoli che ci sono",
            points(Lost=2, Collector=1),
        ),
        Answer(
            "Faccio la giostra di 20.000 leghe sotto i mari contando i metri per cui scendiamo",
            points(Otaku=2, Lost=1),
        ),
        Answer(
            "Gondola al tramonto, finché il gondoliere non mi chiede di scendere", points(Tea=3)
        ),
        Answer("Un secchiello di popcorn per ogni zona del parco", points(Collector=3)),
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
    text = "Agli studi di Harry Potter di Tokyo. Cosa fai lì?"
    image = "harry-potter-tokyo.jpg"
    caption = "Warner Bros. Studio Tour Tokyo: i set e i costumi veri dei film di Harry Potter"
    answers = (
        Answer("Faccio milioni di foto ad ogni angolo", points(Tea=2, Lost=1)),
        Answer("Compro tutte le bacchette", points(Collector=3)),
        Answer("Sputo su chi è un mezzosangue", points(Lost=3)),
        Answer("Recito tutti gli incantesimi a memoria", points(Otaku=3)),
    )


QUESTIONS: tuple[type[Question], ...] = (
    Atterraggio,
    Stile,
    Dotonbori,
    Universal,
    DonQuijote,
    Nara,
    FushimiInari,
    Kimono,
    Monaco,
    Shinkansen,
    Asakusa,
    PokemonCenter,
    Shinjuku,
    DisneySea,
    HarryPotter,
    Karaoke,
    Serata,
    GoldenGai,
    SouvenirMancato,
    Souvenir,
    Partenza,
)
