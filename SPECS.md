# Quiz di Natale — specs

_Agreed 2026-12-12. Decisions: `.session/0001-game-design-and-setup.md`,
`.session/0002-specs.md`, `.session/0003-r1-build.md`, `.session/0005-seats.md`._

A party game. Guests scan a QR code on the TV and play from their phone's browser. The quiz
is about an imaginary trip to Japan. There are no right or wrong answers: every answer gives
points to every category, and at the end each player is sorted into one category and ranked
inside it. The host uses the result to hand out gifts (rules decided later).

## 1. Pages and roles

- **TV page** `/`: the host's laptop, shown on the TV over HDMI. Shows the QR code and the
  lobby, the questions, the results.
- **Host controls** are on the TV page and work only when the page is opened from
  `localhost` (`127.0.0.1` / `::1`). Anyone else who opens `/` sees the same screen without
  buttons, and the server ignores their commands. No password.
- **Player page** `/play`: the QR code's target. Name, then the questions, then the
  player's own card.
- UI language: Italian only.

## 2. Phases

1. **Lobby**: QR code, join URL, the players who joined (with a pixel-art traveller as avatar
   placeholder and a remove button for the host). Host: **Start** (needs at least 1 player).
2. **Question open**: the question (text, optional image) and its 2–4 answers (text,
   optional image) on the TV and on the phones. The TV shows "N/M hanno risposto" and the
   names of who has not answered yet. A player can change their answer while the question
   is open. Host: **Avanti** closes the question.
3. **Question closed**: the TV shows how the room answered: one bar per answer with its
   count. Phones show their own answer, locked. Host: **Avanti** opens the next question;
   after the last one it computes the results and starts the reveal.
4. **Reveal** (slideshow, moved on by the host with **Avanti**): for each category in
   declaration order, skipping empty ones: one category slide (avatar, name, description,
   member count), then one slide per member, **from the least to the most affine** (rank
   N down to #1). A player slide shows the player card (§5).
5. **Summary**: all categories side by side, each with its avatar and its members in rank
   order. Host: **Nuova partita**.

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
- Capacity: about 50 phones.

## 4. Content (declared in code)

- **Categories** in `content/categories.py`: one class per category, subclass of
  `Category`, with `name`, `description`, `emoji` and `avatar` (pixel art: rows of
  characters plus a palette mapping each character to a colour; `.` is transparent), and
  optional `seats`: how many players it takes, one per gift (default: no limit).
  `CATEGORIES` lists them; its order is the declaration order (colours, ties, reveal).
- **Questions** in `content/questions.py`: one class per question, subclass of `Question`,
  with `text`, optional `image` and `caption` (one line under the image, e.g. what a
  place is) and `answers`: 2–4 `Answer(text, points, image=None)`.
  `points` maps **every** category to an integer from 0 to 3. `QUESTIONS` lists them in
  play order.
- **Images**: files in `static/img/`, referred to by file name. SVGs are pixel art, scaled
  without smoothing in a square; other files are photos, shown at their own proportions.
  Placeholders are pixel-art SVGs drawn for this project; the host replaces them. Photos
  under a licence that asks for credit are credited in `static/img/CREDITS.md`.
- Content on `master`: placeholders, 4 categories `W`, `X`, `Y`, `Z` and 10 questions in
  Italian about the trip to Japan. On `game-settings/carbo-viaggio`: the friends' version,
  5 categories with seats = gifts (3 + 3 + 2 + 3 + 2 = 13 players) and 18 questions, 16 of
  them with photos of the places (`.session/0006-carbo-viaggio.md`).
- A test checks the content for hand-editing mistakes: every answer has points for every
  category and only for known ones, points in 0–3, 2–4 answers, images that exist, unique
  category names.

## 5. Scoring and results

- **Score** of a player in a category: sum of the points of their answers.
- **Rating** in a category: `round(100 × score / max)`, where `max` is the sum over all
  questions of the highest points that category can get from one answer (0 if `max` is 0).
- **Assignment**: one player at a time, the most affine first (`.session/0005` §1). At each
  step, every unplaced player's best **rating** (compared exactly, before rounding) among
  the categories that still have seats is considered, and the highest is placed. At equal
  ratings a player with a single best category goes first, then by name (ignoring case); a
  tied player goes to the tied category with the fewest members so far, then to the one
  declared first. Without seat limits everyone lands in their top-rated category, so the
  card's category is the highest axis of its radar; with limits a player can land in a
  lower one. When every seat is taken, the remaining players go to their best category
  anyway.
- **Ranking inside a category**: rating in that category (high first), then the gap to the
  player's best other rating (high first), then name. The gap shown is in rating points.
- **Player card**: avatar of the category, player name, category, big number = rating in
  their own category, radar chart with one axis per category (ratings 0–100), the rating
  per category as a list, rank "#2 di 5"; in a category with `seats`, also "🎁 Ottiene il
  regalo #2 della categoria" (rank ≤ seats). Gift names are not in the game: the host
  hands them out.
- **Phone at the end**: shows "Guarda la TV" until the TV has revealed that player, then
  their card.
- **Results file**: `results/<YYYYmmdd-HHMMSS>.json`, written when the results are
  computed. Holds the categories (name, members in rank order), every player (name,
  answers per question with question and answer text, scores, ratings, category, rank,
  gap) and the questions. No recovery if the server stops.

## 6. Network and QR

- Server: `uv run quiz-server [--host 0.0.0.0] [--port 8765] [--public-url URL]
  [--results-dir results]`.
- The QR code (`/qr.svg`) is generated by the server with `segno`, offline. It points to
  `<public-url>/play`; by default `public-url` is `http://<LAN IP>:<port>`, with the LAN IP
  found automatically.
- Everyone is on the same Wi-Fi. Test from a phone a few days before (some networks isolate
  devices).

## 7. Style

- Lean, light, inspired by Japan with a few hints: off-white paper background, ink-black
  text, one vermilion accent (torii red), thin borders, a small red sun; no heavy
  decoration. Not inspired by any existing quiz game's look.
- Pixel art: category avatars, placeholder images, and a pixel font
  (DotGothic16, SIL Open Font License, bundled in `static/fonts/`) for titles and numbers;
  body text in the system font. Everything works without internet.
- TV readable from across the room; phone with big tap targets.
- Text from players and content is set with `textContent`, never `innerHTML`.

## 8. Done when

- `ruff`, `mypy` and `pytest` are green.
- `simulate.py` drives a full game against a running server with N fake phones over
  WebSockets and checks the results file.
- The pages are checked in a browser.
