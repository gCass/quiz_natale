# 0006 — The friends' version (`game-settings/carbo-viaggio`)

_Date: 2026-12-13 · Status: accepted_

A version of the game for the host's 13 friends, to hand out 13 gifts by category and rank.
Lives on the branch `game-settings/carbo-viaggio`; generic changes go to `master` first and
are brought in from there.

## 1. Five categories, one seat per gift

**Problem.** The gifts come in groups: 3 Japanese ceramics, 3 Pokémon figures from Don
Quijote, a Digimon item and a JoJo gashapon (hobby), a solar daruma and 2 magnets, and two
joke gifts (the host's photo at the Harry Potter Studios, a Persona 5 wafer). 13 players.

**Decision.** Five categories with `seats` = gifts: Maestro del Tè (ceramics, 3),
Acchiappatutto (figures, 3), Otaku Leggendario (Digimon and JoJo, 2), Portafortuna (daruma
and magnets, 3), Turista Disperso (joke, 2). The card shows "Ottiene il regalo #N della
categoria" only; which object is #N is up to the host (the photo goes to #1 of Turista
Disperso). No rule for fewer or more players: there are 13.

**Why.** As agreed with the user; gift names stay out of the code to keep the suspense.

## 2. A first draft of names and questions, for cut and paste

**Problem.** The user wants a funny draft to edit, and will add joke questions themselves.

**Decision.** Names and descriptions play on the gifts without naming the brands (the
Turista Disperso "ended up at a young English wizard's studios"). 12 questions on the trip
to Japan, four answers each, one usually absurd and worth points for Turista Disperso, so
the joke category can fill before the user adds its own questions.

**Why.** Every category gets reachable answers from the start; the user edits text, not
structure.

## 3. A `points()` helper in the questions file

**Problem.** Every answer must give points to all five categories; writing five keys per
answer for 48 answers is long and easy to get wrong when cutting and pasting.

**Decision.** `points(Tea=3, Lucky=1)`: categories by class name, the missing ones get 0, a
misspelt name fails at import (tested).

**Why.** Short to edit, and the content test still checks every answer has every category.

## 4. Original avatars, no franchise art

**Problem.** The categories echo Pokémon, Digimon and JoJo gifts.

**Decision.** Avatars drawn for the project: a tea bowl, a gashapon capsule (clear top with
a toy inside, orange bottom: a first draft with a red top, white bottom and black band looked
too much like a well-known ball, and was redrawn), a game controller, the daruma, a
suitcase.

**Why.** No copy of characters or trademarked designs; the gifts themselves carry the
franchise.

## 5. CI on this branch too

**Problem.** CI ran only for pull requests to `master`.

**Decision.** `checks.yml` here also runs on `game-settings/**` (pull requests and pushes).

**Why.** Content changes on this branch go through pull requests too and must stay green.
