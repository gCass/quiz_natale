# 0006 — R2: "Viaggiando con gli LLM", a trivia quiz

_Date: 2026-12-18 · Status: accepted_

Agreed with the user for a second event: a quiz about LLM curiosities. §4's podium rule for
ties was left to Claude ("you decide how to handle").

## 1. A real trivia quiz, one correct answer per question

Supersedes, for R2, the "no right or wrong answers" design of 0001 and the scoring of
0002 §5, 0003 §1 and 0005.

**Problem.** The new quiz is about facts on LLMs, each proven by a paper. The R1 engine
sorts players by affinity and has no notion of a correct answer.

**Decision.** Every question has 2–4 answers (true/false allowed) and exactly one correct,
worth 1 point. No points for speed, so players can still change their answer until the
host closes the question. Category points, ratings, radar charts and seats (0005) are
removed.

**Why.** The user wants a trivia game. Speed scoring would punish changing one's mind,
which the user wants to keep. Flat points are simple to explain at a party.

## 2. Papers live outside the game; each question keeps its source

**Problem.** After each question the host shows the paper that proves the answer, on a
separate presentation.

**Decision.** The game shows nothing about the paper. Each question declares `source`
(title, authors or lab, year, link) in the code, written to the results file, so the host
can build the slides. Lab blog posts count as sources, not only papers. The questions and
answers are written to be tricky: plausible wrong answers, so that guessing the paper is
hard.

**Why.** The presentation stays independent of the game; the source next to the question
keeps them in step and makes every fact checkable.

## 3. Tiers: 3 podium places, then 3 groups by position

**Problem.** The user still wants avatars and a "catalogue" of players, for about 9 people,
with relative rather than fixed thresholds.

**Decision.** 6 tiers, declared in `content/categories.py` in order: 1st, 2nd, 3rd place,
then 3 groups. Positions follow competition ranking (10, 10, 8 → 1st, 1st, 3rd); ties are
never broken. The players after the podium are split by position into 3 groups of about
the same size, tied players together. An extra tier for players with every answer right
was discussed and dropped by the user.

**Why.** The podium gets its own moment; the rest are grouped without one avatar per
player. Splitting by position keeps every group populated for any score spread.

## 4. The podium holds at most 3 players (Claude's rule)

**Problem.** The user wants at most 3 players on the podium and no tie-breaks, which
clash when a tie straddles 3rd place (e.g. 1st, 2nd, 3rd, 3rd).

**Decision.** Positions join the podium from the top while the podium stays at 3 or fewer
players. A tied group that does not fit stays off it, with everyone below, and starts the
first group. Exception: 4 or more players tied for 1st all stay on the podium, or there
would be no podium at all. A podium player's tier is the place of their position, so a
place can stay empty (1st, 1st, 3rd: no 2nd).

**Why.** It respects both rules without an arbitrary tie-break (speed, name, chance). With
9 players and 10 questions a tie for 1st among 4 or more is very unlikely.

## 5. Reveal 3rd → 1st, then the leaderboard; phones last

Supersedes the reveal of 0002 §5.

**Problem.** One slide per player is slow and is not how a trivia game ends.

**Decision.** The TV shows one slide per podium place with players, from 3rd to 1st, then
the full leaderboard (position, tier avatar, name, tier, score). Phones show "Guarda la
TV" until the leaderboard is on, then the player's tier, position and score. No gifts.

**Why.** The user's flow: suspense on the podium, then everyone at once.

## 6. A new trunk `dday-master`; the Japan quiz stays on `master`

Amends the git workflow of 0002 §7 (branching and merging stay as they were).

**Problem.** The Japan quiz must stay runnable, and the user does not want `master` on
GitHub changed.

**Decision.** `master` is tagged `natale-2026` (pushed). A new branch `dday-master`, made
from it, is the trunk for R2: step branches `r2/step-<n>-<name>` go into it by pull request,
and CI runs on it.

**Why.** One tag freezes the Japan quiz; one trunk keeps the R2 workflow unchanged.

## 7. Look: 8-bit robot action, original art

_Colours superseded by 0006 §8; the whole look by 0006 §9._

Supersedes the style of 0002 §6 for R2.

**Problem.** The user asked for a theme based on Mega Man, Gundam and Digimon, then chose
to follow Mega Man most.

**Decision.** A look inspired by the genre (dark blue, cyan and yellow, chunky pixel
borders, an energy bar), with original robots and images. No names, characters, sprites or
logos from those games; Claude explained it builds homages of a genre, not copies of a
specific game.

**Why.** Guests recognise the mood; the pages do not reproduce someone else's game.

## 8. Synthwave palette

_Superseded by 0006 §9._

Supersedes the colours of §7; the rest of §7 (8-bit style, original art) stays.

**Problem.** After playing a test game, the user liked the 8-bit, nerdy style but not the
dark blue, cyan and yellow palette.

**Decision.** Claude proposed five palettes; the user chose synthwave: deep purple
background with a sunset and a magenta perspective grid, cyan neon frames, magenta
highlight and buttons, mint for right answers, orange for wrong ones. Tier colours stay
gold, silver and bronze for the podium, then cyan, pink and purple; robots, images and the
QR code follow the same palette.

**Why.** "More party, less lab": the mood suits an evening game.

## 9. Light, futuristic look with vector art

Supersedes the look of §7 and §8; original art only, as in §7.

**Problem.** The user wanted a lighter, simpler, whiter theme, less pixel art and more
futuristic.

**Decision.** Near-white background with a faint blueprint grid and soft indigo and cyan
glows; white panels with thin borders, rounded corners and soft shadows; an indigo-to-cyan
gradient for buttons and highlights; system sans-serif and monospace fonts (the bundled
pixel font is removed). Tier avatars, the lobby robot and the question images are
original vector SVGs; a tier's `avatar` is now a file in `static/img/tiers/`. The
synthwave look is kept as the tag `tema-synthwave`.

**Why.** Tried side by side, the user found it "più moderno e più pulito".

