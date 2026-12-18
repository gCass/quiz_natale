# 0001 — Game design and project setup

_Date: 2026-12-12 · Status: accepted (§2 "goes to the category with the highest score" and §4 superseded by 0003 §1; for R2, §2–4 and §6 superseded by 0006 §1, §3, §5)_

Decisions taken while turning the LLM Debate `CLAUDE.md` into this project's.

## 1. A Python server, not a Claude artifact

**Problem.** The game could be a Claude artifact (`room` for live messages, `db` for state)
or a server on the host's laptop, like LLM Debate.

**Decision.** A Python server on the host (FastAPI + WebSockets), with a TV page and a player
page served by it.

**Why.** All players are external guests: an artifact would need each of them to have a
claude.ai account, be invited and log in on their phone. With our own server they scan a QR
code and play, no login. Everyone is on the same Wi-Fi as the host.

## 2. Fixed categories, declared in code

_Assignment rule superseded by 0003 §1._

**Problem.** How players are grouped.

**Decision.** A fixed set of categories (placeholders `W`, `X`, `Y`, `Z` for now: names and
number will change), declared as Python classes. Questions and answers are declared as classes
too. Each answer gives points to every category; a player's score in a category is the sum
over their answers, and the player goes to the category with the highest score.

**Why.** The result is deterministic and explainable, and the host edits the quiz in code,
with no file format to load. The theme is an imaginary trip to Japan.

## 3. Ties go to the least crowded category

**Problem.** A player can tie between two or more categories.

**Decision.** Assign every player with a clear winner first. Then assign tied players in
name order, each to the tied category with the fewest members so far. If that is still a
tie, the category declared first wins.

**Why.** Balances the groups (the categories will be used to hand out gifts) and the result
does not depend on the order players joined.

## 4. Ranking inside a category

_Superseded by 0003 §1._

**Problem.** The host wants to know who belongs to a category most.

**Decision.** Members are ranked by their score in that category, then by the gap to their
second-best category, then by name.

**Why.** Highest score first; the gap rewards a clear-cut profile; the name makes it
deterministic.

## 5. The TV leads the game

**Problem.** Players could answer at their own pace, or all together.

**Decision.** TV-led: one question at a time for everyone, shown on the TV and on the phones;
the host moves to the next one.

**Why.** It is a party game: the room follows the same question together.

## 6. Results on the TV and on the phones

**Problem.** Where the results are shown.

**Decision.** At the end the TV shows one screen per player, moved on by the host: a radar
chart of their category scores ("FIFA player card" style), their stats and their category.
Each phone shows its own player's card. The results are also saved to a JSON file.

**Why.** The TV is the show, the phone lets everyone keep their card, and the JSON lets the
host decide the gifts later.

## 7. Same setup as LLM Debate

**Problem.** Tooling and conventions.

**Decision.** Copied from `../llm-debate`: one `uv` project, Python 3.13, src layout, `ruff`
(line length 100, rules I/UP/B), `mypy` strict, `pytest` running `unittest` suites, the CI
workflow, the two Claude hooks, one file per class in folders by role, trunk-based git on
`master`. Package `quiz_natale`, server command `quiz-server`.

**Why.** Proven on the previous project; no reason to change it.
