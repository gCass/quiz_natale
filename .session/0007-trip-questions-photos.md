# 0007 — Trip questions and photos of the places

_Date: 2026-12-13 · Status: accepted_

## 1. Questions on the real trip, in travel order

**Problem.** The friends' trip went Tokyo (landing at Narita) → shinkansen to Osaka → Kyoto →
Tokyo, with Fushimi Inari, Asakusa, USJ, DisneySea and a heavy night out in Tokyo; the host's
photo gift comes from the Harry Potter Studios in London.

**Decision.** Ten new questions: Dotonbori, USJ (with two real mishaps as answers: the key
locked in the backpack locker, being sick on the Super Mario ride), Nara, Fushimi Inari,
kimono in Gion, shinkansen Kyoto → Tokyo, Asakusa, DisneySea, Golden Gai, Harry Potter.
All 22 questions are kept and ordered as the trip went; Harry Potter is last, after the
"wrong flight to London" answer of the departure question. The host cuts later. The mishap
answers count for Turista Disperso. A proposed "which city stole your heart" question was
dropped by the user.

**Why.** As agreed with the user.

## 2. Captions and photos

**Problem.** Some players do not know what Fushimi Inari or Dotonbori are.

**Decision.** Each place question has a photo and a `caption` saying what the place is, and a
clearer question text. Captions and photo display are generic, so they went to `master`
first (`Question.caption`; non-SVG images keep their proportions and are scaled smoothly).
The pixel font has no `ō`: question texts write "Dotonbori"; captions, in the system font,
may keep macrons.

**Why.** A photo and one line explain a place faster than a longer question.

## 3. Photos from Wikimedia Commons, credited

**Problem.** The host has no photos of their own; photos from the web need a licence.

**Decision.** Freely licensed photos from Wikimedia Commons (CC0, CC BY, CC BY-SA), resized
to at most 1000×700 (about 120 KB each, 1.2 MB in all, so 13 phones load them fast on the
local Wi-Fi). Author, licence and source of each are in `static/img/CREDITS.md`, as the
licences require.

**Why.** Free to use, and the credits travel with the repository that redistributes them.
