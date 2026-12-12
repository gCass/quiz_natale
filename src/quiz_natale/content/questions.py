"""The questions, in play order. Placeholders: change texts, images and points freely.

Every answer gives 0–3 points to every category in `CATEGORIES`. Images are file names in
`static/img/`.
"""

from quiz_natale.content.categories import W, X, Y, Z
from quiz_natale.model.answer import Answer
from quiz_natale.model.question import Question


class Partenza(Question):
    text = "Si parte per il Giappone! Cosa non può mancare in valigia?"
    image = "fuji.svg"
    answers = (
        Answer("Bacchette personali e un elenco di ristoranti", {W: 3, X: 0, Y: 1, Z: 0}),
        Answer("Una guida dei templi piena di segnalibri", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("Caricabatterie e scarpe da ballo", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Pigiama comodo e mascherina per dormire", {W: 1, X: 0, Y: 0, Z: 3}),
    )


class Atterraggio(Question):
    text = "Atterri a Tokyo alle 6 di mattina. Prima mossa?"
    answers = (
        Answer("Colazione al mercato del pesce", {W: 3, X: 1, Y: 0, Z: 0}),
        Answer("Dritto al santuario, prima della folla", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("Non ho dormito in aereo: si va subito in giro", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Check-in e pisolino", {W: 0, X: 0, Y: 0, Z: 3}),
    )


class Assaggio(Question):
    text = "Cosa assaggi per primo?"
    answers = (
        Answer("Ramen", {W: 3, X: 0, Y: 2, Z: 0}, image="ramen.svg"),
        Answer("Sushi", {W: 2, X: 2, Y: 0, Z: 0}, image="sushi.svg"),
        Answer("Dango", {W: 1, X: 0, Y: 1, Z: 2}, image="dango.svg"),
        Answer("Matcha", {W: 0, X: 2, Y: 0, Z: 3}, image="matcha.svg"),
    )


class Torii(Question):
    text = "Davanti a un torii rosso. Cosa fai?"
    image = "torii.svg"
    answers = (
        Answer("Leggo ogni cartello e la sua storia", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("Foto, foto, foto", {W: 0, X: 1, Y: 3, Z: 0}),
        Answer("Cerco il chiosco di snack più vicino", {W: 3, X: 0, Y: 0, Z: 1}),
    )


class Treno(Question):
    text = "Il tuo posto preferito sullo shinkansen?"
    answers = (
        Answer("Finestrino, per vedere il Fuji", {W: 0, X: 2, Y: 0, Z: 2}),
        Answer("Vicino al carrello del bento", {W: 3, X: 0, Y: 0, Z: 1}),
        Answer("Ovunque: dormo appena parte", {W: 0, X: 0, Y: 1, Z: 3}),
        Answer("In piedi tra i vagoni, a chiacchierare", {W: 0, X: 0, Y: 3, Z: 0}),
    )


class Sera(Question):
    text = "È sera a Osaka. Dove ti troviamo?"
    answers = (
        Answer("In un izakaya minuscolo", {W: 3, X: 0, Y: 2, Z: 0}),
        Answer("In una sala karaoke, microfono in mano", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Al castello illuminato", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("In camera, con un tè e un film", {W: 0, X: 0, Y: 0, Z: 3}),
    )


class Souvenir(Question):
    text = "Il souvenir che riporti a casa?"
    answers = (
        Answer("Dolci di ogni regione", {W: 3, X: 0, Y: 0, Z: 1}),
        Answer("Un goshuin, il libretto dei timbri dei templi", {W: 0, X: 3, Y: 0, Z: 0}),
        Answer("Gadget da un negozio di videogiochi", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Un gatto portafortuna", {W: 0, X: 1, Y: 0, Z: 3}),
    )


class Pioggia(Question):
    text = "Piove tutto il giorno. Piano B?"
    answers = (
        Answer("Tour dei food hall sotto i grandi magazzini", {W: 3, X: 0, Y: 1, Z: 0}),
        Answer("Museo nazionale", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("Sala giochi a più piani", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Onsen al coperto", {W: 0, X: 0, Y: 0, Z: 3}),
    )


class Regola(Question):
    text = "Quale regola del galateo giapponese adotti per sempre?"
    answers = (
        Answer("Si dice «itadakimasu» prima di mangiare", {W: 3, X: 1, Y: 0, Z: 0}),
        Answer("Ci si inchina per ringraziare", {W: 0, X: 3, Y: 0, Z: 1}),
        Answer("Il karaoke non si rifiuta mai", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("In casa si cammina in pantofole", {W: 0, X: 0, Y: 1, Z: 3}),
    )


class Ritorno(Question):
    text = "Ultimo giorno. Come lo passi?"
    answers = (
        Answer("Ultima scorpacciata di street food", {W: 3, X: 0, Y: 1, Z: 0}),
        Answer("Il giardino zen che mi mancava", {W: 0, X: 3, Y: 0, Z: 2}),
        Answer("Festa d'addio fino al volo", {W: 0, X: 0, Y: 3, Z: 0}),
        Answer("Lentamente, senza sveglia", {W: 0, X: 0, Y: 0, Z: 3}),
    )


QUESTIONS: tuple[type[Question], ...] = (
    Partenza,
    Atterraggio,
    Assaggio,
    Torii,
    Treno,
    Sera,
    Souvenir,
    Pioggia,
    Regola,
    Ritorno,
)
