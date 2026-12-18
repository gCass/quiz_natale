# Viaggiando con gli LLM — specs

_R2, agreed 2026-12-18 on the trunk `dday-master`. Decisions: `.session/0006-trivia.md`;
earlier ones in `.session/0001`–`0005`. The Japan quiz of R1 is the tag `natale-2026`._

A trivia party game about curiosities of large language models. Guests scan a QR code on
the TV and play from their phone's browser. Every question has exactly one correct answer,
worth 1 point. After each question the host shows, on a separate presentation that is not
part of the game, the paper or lab post that proves the answer. At the end the TV reveals
the podium and the full leaderboard, and every player gets a tier.

## 1. Pages and roles

- **TV page** `/`: the host's laptop, shown on the TV over HDMI. Shows the QR code and the
  lobby, the questions, the results.
- **Host controls** are on the TV page and work only when the page is opened from
  `localhost` (`127.0.0.1` / `::1`). Anyone else who opens `/` sees the same screen without
  buttons, and the server ignores their commands. No password.
- **Player page** `/play`: the QR code's target. Name, then the questions, then the
  player's own result.
- UI language: Italian only.

## 2. Phases

1. **Lobby**: QR code, join URL, the players who joined (with a pixel-art robot as avatar
   and a remove button for the host). Host: **Start** (needs at least 1 player).
2. **Question open**: the question (text, optional image) and its 2–4 answers (text,
   optional image) on the TV and on the phones. The TV shows "N/M hanno risposto" and the
   names of who has not answered yet. A player can change their answer while the question
   is open. No timer and no points for speed. Host: **Avanti** closes the question.
3. **Question closed**: the TV shows how the room answered (one bar per answer with its
   count) and marks the correct answer. Each phone shows its own answer, locked, and
   whether it was right. The host now shows the source on the other presentation, then
   comes back. Host: **Avanti** opens the next question; after the last one it computes
   the results and starts the reveal.
4. **Reveal** (moved on by the host with **Avanti**): one slide per podium place that has
   players, from 3rd to 1st: the tier's avatar and name, the players in it and their score.
   Phones show "Guarda la TV".
5. **Summary**: the full leaderboard on the TV: position, tier avatar, name, tier, score.
   Now every phone shows its result (§5). Host: **Nuova partita**.

**Nuova partita** keeps the players and clears all answers and results, back to the lobby.

## 3. Players

- **Name**: trimmed, 1–20 characters, unique ignoring case. A taken name is refused with
  "Nome già usato".
- **Join**: allowed in the lobby and while questions run (open or closed). A late joiner
  gets 0 points for the questions already closed. Not allowed during reveal and summary
  ("La partita è finita, aspetta la prossima").
- **Reconnect**: on join the server gives the page a random token, which the page keeps in
  `localStorage`. With the token the page rejoins as the same player after a lock screen,
  a reload or a lost connection. Without the token nobody can take another player's name.
  The page reconnects by itself every 2 s; the server sends the whole state on connect.
- **Remove**: the host can remove a player in the lobby only. Their page forgets the token
  and goes back to the name screen.
- **Missed question**: 0 points for it.
- Capacity: about 50 phones; the game is planned for about 9.

## 4. Content (declared in code)

- **Tiers** in `content/categories.py`: one class per tier, subclass of `Category`, with
  `name`, `description`, `emoji` and `avatar` (pixel art: rows of characters plus a
  palette mapping each character to a colour; `.` is transparent). `CATEGORIES` lists
  them: first the 3 podium places (1st, 2nd, 3rd), then the groups after the podium,
  best first (3 groups).
- **Questions** in `content/questions.py`: one class per question, subclass of `Question`,
  with `text`, optional `image` and `caption`, `answers`: 2–4
  `Answer(text, correct=False, image=None)` with exactly one correct, and `source`: the
  paper or post that proves the answer (title, authors or lab, year, link), never shown in
  the game. A true/false question has the two answers "Vero" and "Falso". `QUESTIONS`
  lists them in play order.
- **Images**: files in `static/img/`, referred to by file name. SVGs are pixel art, scaled
  without smoothing in a square; other files are photos, shown at their own proportions.
  Photos under a licence that asks for credit are credited in `static/img/CREDITS.md`.
- A test checks the content for hand-editing mistakes: 2–4 answers, exactly one correct,
  a source on every question, images that exist, unique tier names, square avatars in
  their palette, more tiers than podium places.

## 5. Scoring and results

- **Score**: 1 point per correct answer; a missed question gives 0.
- **Position**: standard competition ranking: players with the same score share a
  position, and the next position skips (10, 10, 8 → 1st, 1st, 3rd). Ties are never
  broken; inside a position players are listed by name (ignoring case).
- **Podium**: at most 3 players. Positions are taken from the top while they fit: a tied
  group that would bring the podium over 3 players stays off it, and so does everyone
  below. Exception: when 4 or more players tie for 1st they are all on the podium. A
  podium player's tier is the podium place of their position (1st, 2nd or 3rd); a place
  can stay empty (1st, 1st, 3rd).
- **Groups after the podium**: the other players, in leaderboard order, are split by
  position into 3 groups of about the same size; tied players stay together. With `n`
  players left, a tied group starting at index `i` (0-based) goes to group
  `min(2, 3·i // n)`. Some groups can stay empty.
- **Phone at the end**: "Guarda la TV" until the leaderboard is on the TV, then the
  player's result: tier avatar and name, tier description, position ("3° su 9") and score
  ("7/10").
- **Results file**: `results/<YYYYmmdd-HHMMSS>.json`, written when the results are
  computed. Holds the leaderboard (name, position, score, tier, and per question the
  question, the chosen answer and whether it was correct) and the questions (text,
  answers, correct answer, source). No recovery if the server stops.

## 6. Network and QR


- Server: `uv run quiz-server [--host 0.0.0.0] [--port 8765] [--public-url URL]
  [--results-dir results]`.
- The QR code (`/qr.svg`) is generated by the server with `segno`, offline. It points to
  `<public-url>/play`; by default `public-url` is `http://<LAN IP>:<port>`, with the LAN IP
  found automatically.
- Everyone is on the same Wi-Fi. Test from a phone a few days before (some networks isolate
  devices).

## 7. Style

- 8-bit robot-action look, inspired by the Mega Man games but with original art only: no
  names, characters, sprites or logos from existing games. Synthwave palette: deep purple
  background with a sunset and a magenta perspective grid, light text, cyan neon frames,
  magenta highlight, chunky pixel borders, faint scanlines; the question number as a
  segmented energy bar.
- Pixel art: tier avatars (original robots), the lobby robot, placeholder images, and a
  pixel font (DotGothic16, SIL Open Font License, bundled in `static/fonts/`) for titles
  and numbers; body text in the system font. Everything works without internet.
- TV readable from across the room; phone with big tap targets.
- Text from players and content is set with `textContent`, never `innerHTML`.

## 8. Done when

- `ruff`, `mypy` and `pytest` are green.
- `simulate.py` drives a full game against a running server with N fake phones over
  WebSockets and checks the results file.
- The pages are checked in a browser.
