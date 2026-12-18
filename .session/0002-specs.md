# 0002 — Specs

_Date: 2026-12-12 · Status: accepted (for R2, §5 superseded by 0006 §1 and §5, the style of §6 by 0006 §7)_

Decisions agreed while writing `SPECS.md`. The details are there; this file keeps the why.

## 1. Specs live in `SPECS.md`, committed

**Problem.** `.plans/` is gitignored, and the specs must travel with the code.

**Decision.** `SPECS.md` in the project root. `.plans/IDEA.md` stays as the idea and its
history.

**Why.** Claude works on the project alone from the specs; they must be in the repository.

## 2. TV-led flow with a closed-question step

**Problem.** What happens between two questions, and whether there is a timer.

**Decision.** Phases lobby → question open → question closed → … → reveal → summary. No
timer: the TV shows who has not answered, the host presses **Avanti**. A closed question
shows how the room answered. Answers can change while the question is open; a missed
question gives 0 points; late joiners are allowed until the reveal.

**Why.** No right answers means no race; the host knows the room better than a timer. The
answer bars give the room something to talk about.

## 3. Players: unique name and a reconnect token

**Problem.** Phones lock and reload; two guests could pick the same name.

**Decision.** Unique name ignoring case; the server gives a token kept in `localStorage`
and used to rejoin. The host can remove a player in the lobby.

**Why.** Reconnecting is the common case on phones; the token stops a guest from taking
someone else's place.

## 4. Host controls only from `localhost`

**Problem.** Every guest on the Wi-Fi can open the TV page.

**Decision.** The server accepts host commands only from a TV page opened on `127.0.0.1` /
`::1`.

**Why.** The TV is the host's laptop over HDMI. No password to type at a party.

## 5. Results: ratings 0–100, reveal from least to most affine

**Problem.** How to show a player's profile and keep some suspense.

**Decision.** Rating per category = score / maximum possible, 0–100, drawn as a radar chart
on a player card. The reveal goes category by category, members from the last rank to #1;
a phone shows its card only once the TV has revealed it. Results are saved as JSON.

**Why.** A 0–100 rating reads at a glance whatever the number of questions. The order
builds up to the strongest member.

## 6. Images and pixel-art style

**Problem.** The host wants images in questions and answers, and a Japan-inspired, lean
style with pixel art.

**Decision.** Optional `image` on questions and answers, files in `static/img/`.
Pixel-art avatars per category, declared in code as character grids; placeholder images as
pixel-art SVGs drawn for the project. Pixel font DotGothic16 (OFL) bundled for titles and
numbers. Light paper background, ink text, one vermilion accent.

**Why.** Images served by our server work offline. Grids in code keep the avatars next to
their category. DotGothic16 is a pixel font with a Japanese flavour, free to bundle.

## 7. Claude works alone, as a bot

**Problem.** The host wants Claude to develop freely from the specs.

**Decision.** Claude creates branches, commits, opens pull requests and merges them on
`gCass/quiz_natale`. Commits are authored by
`quiz-bot (Claude) <quiz-bot@users.noreply.github.com>`, pull request titles start with
`[bot]` and carry the `bot` label. Claude runs the full test suite locally before every
push.

**Why.** The suite runs in seconds; marking the work as the bot's keeps it apart from the
host's own commits.
