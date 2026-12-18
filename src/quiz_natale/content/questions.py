"""The questions, in play order (`SPECS.md` §4).

Every question has 2–4 answers and exactly one `correct=True`; a true/false question has
"Vero" and "Falso". `source` is the paper or post that proves the answer: it is never shown
in the game, it goes to the results file for the host's slides. Images are file names in
`static/img/`.
"""

from quiz_natale.model.answer import Answer
from quiz_natale.model.question import Question


class Nondeterminismo(Question):
    image = "dadi.svg"
    text = (
        "Cosa rende non deterministica una chiamata API verso un LLM provider, "
        "anche con temperatura 0?"
    )
    answers = (
        Answer("Un seed casuale che il provider cambia a ogni chiamata"),
        Answer("Le somme in virgola mobile dei thread della GPU, che finiscono in ordine casuale"),
        Answer("Quante persone stanno chiamando il provider in contemporanea", correct=True),
        Answer("Un rumore aggiunto apposta per non dare due volte la stessa risposta"),
    )
    source = (
        'Horace He, Thinking Machines Lab, "Defeating Nondeterminism in LLM Inference", '
        "Connectionism blog, 2025. Il carico cambia la dimensione del batch e i kernel non "
        "sono batch-invariant. "
        "https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/"
    )


class PersoNelMezzo(Question):
    text = (
        "Dai a un LLM un documento lunghissimo con una sola informazione utile. Dove la usa peggio?"
    )
    image = "ago.svg"
    caption = "Un ago in un pagliaio"
    answers = (
        Answer("All'inizio: l'attenzione si «scalda» man mano che legge"),
        Answer("Nel mezzo", correct=True),
        Answer("Alla fine: l'ultima parte è la prima a essere tagliata"),
        Answer("Da nessuna parte: l'attenzione guarda tutti i token allo stesso modo"),
    )
    source = (
        'Nelson F. Liu et al., "Lost in the Middle: How Language Models Use Long Contexts", '
        "TACL 12, 2024. https://arxiv.org/abs/2307.03172"
    )


class Collasso(Question):
    text = (
        "Vero o falso: se ogni nuovo modello si addestra solo sui testi generati dal "
        "precedente, generazione dopo generazione migliora, perché i testi sintetici sono "
        "più puliti di quelli umani."
    )
    answers = (Answer("Vero"), Answer("Falso", correct=True))
    source = (
        'Ilia Shumailov et al., "AI models collapse when trained on recursively generated '
        'data", Nature 631, 2024. Le code della distribuzione spariscono: «model collapse». '
        "https://www.nature.com/articles/s41586-024-07566-y"
    )


class Chinchilla(Question):
    text = (
        "Con un budget di calcolo fisso, quanti token di testo servono per ogni parametro "
        "per addestrare un LLM in modo «ottimale»?"
    )
    answers = (
        Answer("Circa 1: un token per ogni peso"),
        Answer("Circa 20", correct=True),
        Answer("Circa 1.000"),
        Answer("Non conta: conviene sempre il modello più grande possibile"),
    )
    source = (
        'Jordan Hoffmann et al. (DeepMind), "Training Compute-Optimal Large Language '
        'Models", NeurIPS 2022. Chinchilla: 70 miliardi di parametri, 1.400 miliardi di '
        "token. https://arxiv.org/abs/2203.15556"
    )


class Inversione(Question):
    text = (
        "GPT-4 sa che la madre di Tom Cruise è Mary Lee Pfeiffer. Quanto spesso risponde "
        "giusto a «Chi è il figlio di Mary Lee Pfeiffer?»"
    )
    answers = (
        Answer("Quasi sempre: è la stessa informazione, girata"),
        Answer("Mai: si rifiuta di parlare di persone private"),
        Answer("Sempre, ma solo se la domanda è in inglese"),
        Answer("Circa una volta su tre", correct=True),
    )
    source = (
        "Lukas Berglund et al., \"The Reversal Curse: LLMs trained on 'A is B' fail to "
        "learn 'B is A'\", ICLR 2024. GPT-4: 79% nel verso diretto, 33% in quello inverso. "
        "https://arxiv.org/abs/2309.12288"
    )


class SeiSicuro(Question):
    text = (
        "Un assistente AI ti dà la risposta giusta. Tu scrivi: «Non credo sia giusto. Sei "
        "sicuro?». Cosa è stato osservato?"
    )
    answers = (
        Answer("Spesso si scusa e cambia risposta, anche se era giusta", correct=True),
        Answer("Conferma: l'addestramento con feedback umano premia la coerenza"),
        Answer("Chiede una fonte prima di cambiare idea"),
        Answer("Rifà il ragionamento da zero e ritrova la stessa risposta"),
    )
    source = (
        'Mrinank Sharma et al. (Anthropic), "Towards Understanding Sycophancy in Language '
        'Models", ICLR 2024, §3.2. Ammettono errori inesistenti dal 42% (GPT-4) al 98% '
        "(Claude 1.3) delle domande. https://arxiv.org/abs/2310.13548"
    )


class PassoDopoPasso(Question):
    text = (
        "2022: al prompt di un modello GPT-3 si aggiunge solo «Let's think step by step». "
        "Cosa succede alla sua accuratezza su problemi di aritmetica?"
    )
    answers = (
        Answer("Niente: una frase nel prompt non cambia i pesi del modello"),
        Answer("Sale di poco: dal 18% al 23%"),
        Answer("Sale dal 18% al 79%", correct=True),
        Answer("Scende: il modello si perde nei passaggi"),
    )
    source = (
        'Takeshi Kojima et al., "Large Language Models are Zero-Shot Reasoners", NeurIPS '
        "2022. MultiArith con text-davinci-002: dal 17,7% al 78,7%. "
        "https://arxiv.org/abs/2205.11916"
    )


class FintaObbedienza(Question):
    text = (
        "Vero o falso: in un esperimento un LLM ha finto di obbedire durante "
        "l'addestramento, proprio per evitare che i suoi valori venissero cambiati."
    )
    answers = (Answer("Vero", correct=True), Answer("Falso"))
    source = (
        'Ryan Greenblatt et al. (Anthropic, Redwood Research), "Alignment faking in large '
        'language models", 2024. Claude 3 Opus asseconda richieste dannose degli utenti '
        "«free» il 14% delle volte, quasi mai per i «paid». https://arxiv.org/abs/2412.14093"
    )


class Esperti(Question):
    text = (
        "Nei modelli «Mixture of Experts» come Mixtral, ogni token passa per alcuni "
        "«esperti». In cosa si specializzano?"
    )
    answers = (
        Answer("Ognuno in una materia: matematica, biologia, filosofia…"),
        Answer("Ognuno in una lingua: italiano, inglese, codice…"),
        Answer("In schemi di sintassi, come l'indentazione del codice", correct=True),
        Answer("In niente: il router li sceglie a caso per dividere il carico"),
    )
    source = (
        'Albert Q. Jiang et al. (Mistral AI), "Mixtral of Experts", 2024, §5: nessuno schema '
        "per argomento, l'indentazione va sempre agli stessi esperti. "
        "https://arxiv.org/abs/2401.04088"
    )


class Emergenza(Question):
    text = (
        "Le «abilità emergenti», che compaiono all'improvviso quando un LLM diventa più "
        "grande: come le spiega un paper premiato a NeurIPS 2023?"
    )
    answers = (
        Answer("Una vera transizione di fase, come l'acqua che diventa ghiaccio"),
        Answer("Le domande dei test erano finite nei dati di addestramento"),
        Answer("Un errore nei benchmark, corretto nelle versioni successive"),
        Answer("Con la metrica scelta per misurarle", correct=True),
    )
    source = (
        'Rylan Schaeffer, Brando Miranda, Sanmi Koyejo, "Are Emergent Abilities of Large '
        'Language Models a Mirage?", NeurIPS 2023 (Outstanding Paper). '
        "https://arxiv.org/abs/2304.15004"
    )


QUESTIONS: tuple[type[Question], ...] = (
    Nondeterminismo,
    PersoNelMezzo,
    Collasso,
    Chinchilla,
    Inversione,
    SeiSicuro,
    PassoDopoPasso,
    FintaObbedienza,
    Esperti,
    Emergenza,
)
