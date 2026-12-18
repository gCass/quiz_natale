# 0003 — R1 build decisions

_Date: 2026-12-12 · Status: accepted (the assignment order of §1 superseded by 0005 §1; for R2, §1 superseded by 0006 §1)_

Decisions Claude took on its own while building R1, as the user asked ("decide on your own,
record the ADRs"). The user reads them afterwards.

## 1. Assign and rank by rating, not raw points

_Assignment order superseded by 0005 §1; comparing ratings and the ranking still hold._

Supersedes the assignment rule of 0001 §2 and the ranking of 0001 §4.

**Problem.** A 20-player simulation put Paolo in W with rating 43 while his Z rating was
46. Assignment used raw points, the card shows ratings (points / what the category can
reach), and the categories can reach different totals. The card's category was not the top
axis of its own radar.

**Decision.** Assignment and ranking compare each player's exact share of the maximum
(`Scoreboard.shares`, a `Fraction`), i.e. the rating before rounding. Tie rule unchanged
(clear winners first, tied players by name to the least crowded tied category, then the
first declared). Inside a category: share, then the share gap to the best other category,
then name. `PlayerResult.gap` is reported in rating points.

**Why.** The screen and the rule now agree; a category that is easy to score in no longer
pulls players in. Exact fractions keep ties real ties (no rounding artefacts). Balancing
the content so every category has the same maximum was rejected: one edited question would
break it again. Rerun of the simulation: every player's category is their top rating.

## 2. The server sends the whole state after every change

**Problem.** Screens could get small events (deltas) or the full state.

**Decision.** After every change `Game.push()` sends `view_state` to every TV and
`player_state` to every phone; a new connection gets the same.

**Why.** Reconnecting phones and reloaded pages need no special path. The state is a few KB;
with about 50 phones and one change per tap it is far from any limit.

## 3. Host = the address of the TV socket

**Problem.** `SPECS.md` §1 limits host commands to `localhost`; tests connect as
`"testclient"`.

**Decision.** `create_app(..., host_addresses)` with default `{"127.0.0.1", "::1"}`; the TV
socket is the host when its client address is in the set. Tests pass `{"testclient"}`.

**Why.** One rule, no password, testable without faking the network.

## 4. **Nuova partita** keeps the players

**Problem.** After a game the room usually plays again with the same people.

**Decision.** `new_game` clears answers and results and keeps the players (as `SPECS.md` §2
says). `simulate.py` removes leftover players before it joins its own.

**Why.** Guests do not have to type their name again; the host removes who left.

## 5. Lobby avatar: a pixel-art traveller

**Problem.** `SPECS.md` §2 shows players in the lobby "with their avatar placeholder", but a
player has no category before the end.

**Decision.** The same small traveller (straw hat, 10×10 pixels, `TRAVELLER` in
`common.js`) for everyone in the lobby.

**Why.** Keeps the pixel style without hinting at a category.

## 6. The pixel font is bundled whole

**Problem.** DotGothic16 is 2 MB because it holds the Japanese glyphs; a Latin subset would
be about 50 KB. Running the subsetting tool (`pyftsubset` via `uvx`) was blocked.

**Decision.** Bundle the original file with its licence (`static/fonts/`), unmodified.

**Why.** Each phone downloads it once (browser cache); on a local Wi-Fi that is a few
seconds. Subsetting stays a possible improvement.

## 7. Delivery: stacked branches, explicit merge messages

**Problem.** The branches were built locally before push access existed, each on top of the
previous one; `master` had no tests, so a specs-only PR would fail CI.

**Decision.** Steps 1 and 2 went in one PR; every later branch was rebased onto `master`
after the previous squash merge. Merges pass an explicit subject (with `[bot]`) and body to
`gh pr merge`, so GitHub adds no automatic `Co-authored-by` trailer.

**Why.** `master` stays green at every merge; the history keeps one commit per step.

## 8. Test conventions specific to this repo

**Problem.** Two tooling details came up while writing tests.

**Decision.** Test helpers are imported by bare module name (`from sample_quiz import ...`,
like LLM Debate's fakes) and need unique file names. Ruff's `RUF012` is off, because
declarative content classes hold dict literals (`palette`).

**Why.** Importing `tests.model.sample` made mypy see the file under two module names; and
annotating every palette with `ClassVar` would clutter the content files the host edits.
