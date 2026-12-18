# 0005 — Seats: categories with a limited number of places

_Date: 2026-12-13 · Status: accepted (for R2, superseded by 0006 §1: no seats)_

Agreed with the user for the game with friends (one gift per place), built on `master`
because any game can use it.

## 1. A category can have seats; players are placed most affine first

Supersedes the assignment order of 0003 §1 (clear winners first, then tied players).

**Problem.** The host has a fixed number of gifts per category (e.g. 3 ceramics, 2 hobby
items). Assigning everyone to their top category can put 6 people where there are 3 gifts.

**Decision.** `Category.seats` (optional, default `None` = no limit). `Scoreboard` places one
player at a time: among the unplaced players, the one with the highest exact rating in a
category that still has seats goes first; at equal ratings a player with a single best
category before a tied one, then by name; a tied player goes to the least crowded tied
category, then the first declared. When every seat is taken, the rest go to their best
category anyway (no join limit, as the user asked: the number of players is known).

**Why.** The most affine players get the places they fit best; whoever finds a category full
lands in their next best, which is deterministic and explainable. Without seats the result
is the same as before for clear winners (everyone in their top category); only the order in
which tied players see the crowding changed, and the existing tie tests still pass.

## 2. The card says which gift, by number only

**Problem.** The host wants suspense and hands out the gifts themselves.

**Decision.** In a category with `seats`, the player card adds "🎁 Ottiene il regalo #N
della categoria" with N = the player's rank, if N ≤ seats. Gift names are not in the code.

**Why.** The host keeps control of which object is gift #1; the screen only says the order.

## 3. No rule for fewer players than seats

**Problem.** With fewer players than gifts some seats stay empty, and which ones depends on
the answers.

**Decision.** Nothing special: empty seats simply stay empty.

**Why.** The user confirmed the exact number of players; extra logic would never run.
