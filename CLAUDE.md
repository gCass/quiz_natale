# Quiz di Natale

R2, "Viaggiando con gli LLM": a trivia party game. Guests scan a QR code on the TV, answer
questions about LLM curiosities on their phones (one correct answer each, 1 point), and end
on a leaderboard with tiers (3 podium places, then 3 groups). After each question the host
shows the proving paper on a separate presentation. The R1 Japan quiz is the tag
`natale-2026` on `master`.

## Specs and plans

- **`SPECS.md`** (committed) is the agreed behaviour of the game. Read it first; build what
  it says. Change it only with the user's agreement, and record why in `.session/`.
- Design notes live in `.plans/` (gitignored). `.plans/IDEA.md` holds the original idea.
- Don't build features that depend on an open question without asking which way it was
  decided.
- New plans go in `.plans/` too, not in the project root. When there is a release plan, it is
  `.plans/RELEASE_PLAN.md`.

## Decision records

- Decisions are recorded as simple ADRs in `.session/`: for each decision, the problem,
  what we decided and why.
- One file groups several decisions: `.session/NNNN-short-title.md`, numbered in order.
  When enough agreed decisions have piled up since the last file, suggest writing a new one;
  don't write it without the user's go.
- Record a decision only after the user agreed to it, not while it is still being discussed.
- Never rewrite an accepted entry. If a decision changes, add a new entry that says which
  one it supersedes, and mark the old one `superseded by NNNN §n`.

## Git workflow

- Trunk-based. The trunk is `dday-master` (remote `origin`, GitHub), made from `master` for
  R2 (`.session/0006-trivia.md` §6). `master` holds R1 (tag `natale-2026`): never commit to
  it or merge into it. Never commit directly to `dday-master` either.
- One short-lived branch per release step, or per sub-part when a step is big:
  `r<release>/step-<n>-<short-name>`, e.g. `r2/step-2-trivia`.
- Each branch goes into `dday-master` through a pull request (`--base dday-master`),
  squash-merged, then deleted.
- `dday-master` always works: `ruff`, `mypy` and `pytest` green before every merge.
  GitHub Actions (`.github/workflows/checks.yml`) runs the same checks on every pull request
  to `master` or `dday-master` and every push to them.
- Claude may branch, commit, push, open pull requests and merge them on its own
  (`.session/0002-specs.md` §7), as a bot: commit with
  `git -c user.name="quiz-bot (Claude)" -c user.email=quiz-bot@users.noreply.github.com commit`,
  pull request titles start with `[bot]` and carry the `bot` label. No `Co-Authored-By` line.
  Run the full `ruff` / `mypy` / `pytest` locally before every push.

## Keeping this file current

- Update this file directly whenever a change makes it inaccurate (layout, commands,
  architecture, conventions), and say so in one line.
- A project hook (`.claude/hooks/claude_md_reminder.py`, wired in `.claude/settings.json`)
  reminds Claude after every write to `.session/`, `.plans/`, `pyproject.toml` or `src/`.
  When new top-level code folders are created, add them to its `WATCHED` list if they hold
  things this file describes.
- A second hook (`.claude/hooks/mypy_check.py`, same wiring) runs `uv run mypy` after every
  write to a `.py` file and sends the errors back; fix them in the same turn.
- `.claude/` and `.plans/` are gitignored, as in LLM Debate.

## Code structure

One `uv` project, Python 3.13, src layout, package `src/quiz_natale/`
(`.session/0001-game-design-and-setup.md` §7). Same conventions as `../llm-debate`:

- **One file per class, folders by role.** Files with no class are the exception (type
  aliases, `content/` data modules, package `__init__.py` holding a union). Constants live
  in the file of the class that uses them.
- `controllers/`: network entry points only (FastAPI app, one file per WebSocket endpoint).
- `services/`: state living in the server process, one instance each in `app.state`.
  Never `await` between reading and changing state.
- `model/`: business logic, pure: no network, clock or files. Event methods take `now` when
  they need it and return what to send.
- `content/`: data edited by hand: categories, questions and answers as declarative
  classes.
- `static/`: pages in plain HTML/JS, no build step, no external resources (the network may
  have no internet): system font plus the bundled pixel font. Text from players is set
  with `textContent`, never `innerHTML`. Phones drop
  the WebSocket when the screen locks: pages reconnect and the server resends the whole
  state on connect.

Built so far:

- `model/`: `Category` (a tier: name, description, emoji, avatar SVG file), `Question`
  (declarative bases with `describe()` for the pages, which never carries the correct
  answer; `correct()`, optional `image` and `caption`, `source` for the host's slides),
  `Answer` (text, `correct`, image), `Player` (name, token, answers), `Scoreboard` (1 point
  per correct answer, competition ranking with no tie-break, at most `PODIUM` = 3 players on
  the podium, the rest split by position into the groups; `.session/0006-trivia.md`
  §3–4) → `Results` (`PlayerResult`s in leaderboard order, `members(tier)`), `QuizError`
  (Italian message for the user), `types.py` (`Phase`). `Quiz` holds one game: `join` /
  `by_token` / `remove`, `start`, `answer`, `advance` (the host's **Avanti** for every
  phase), `new_game`; `slides` are the podium places to reveal, 3rd to 1st; reads `counts`,
  `missing`, `report` (the results file).
- `services/`: `Hub` (TV sockets with their host flag, player pages by token; a newer page
  of the same player closes the older with code 4000; `send` ignores closed sockets and
  closes a page whose send takes over `SEND_TIMEOUT` = 2 s with code 4001,
  `.session/0004-stalled-phones.md`),
  `Game` (applies host commands `advance` / `remove` / `new_game` and phone messages
  `hello` / `join` / `answer` to the `Quiz`, then `push()`es the whole state: `view_state`
  to every TV, `player_state` to every page; writes `results/<YYYYmmdd-HHMMSS>.json` when
  the results are computed, `-2`, `-3` … if the name exists). `correct` is sent only
  while a question is closed; phones get their `result` (and `categories`) only once the
  leaderboard is on. `Socket` is the protocol both use.
- `controllers/`: `app.py` (`create_app(results_dir, public_url, host_addresses)`, pages at
  `/` and `/play`, `/static`, `/qr.svg` with `segno`, `lan_ip()`, `quiz-server`'s `main()`),
  `view_socket.py` (`/ws/view`; host = client address in `host_addresses`, default
  localhost), `play_socket.py` (`/ws/play`).
- `static/`: `viewer.html` (TV: lobby with QR and robot chips, question with an energy bar,
  answer bars and the correct answer when closed, one podium slide per place, the
  leaderboard in one column up to `BOARD_ROWS` = 9, else two; host buttons and Space / →
  only when `host`), `player.html` (name, waiting, answers as buttons or image tiles,
  ✓ / ✗ when closed, result; token and name in `localStorage`), shared `common.js` (`el`,
  `avatar` (an `<img>` from `static/img/tiers/`), `ROBOT` lobby avatar, `COLORS` per tier, `energyBar`, `resultCard`,
  `connect` with 2 s reconnect, stop on close code 4000) and `style.css` (light, futuristic
  look on trial; the synthwave look is the tag `tema-synthwave`); the DotGothic16 font (OFL)
  in `static/fonts/`, unused by the light look.
- `SETUP.md`: the host's guide (install, editing the quiz, Wi-Fi test, the night, problems).
- `simulate.py` (root): plays a full game against a running server with N fake phones and
  checks the leaderboard, the results file and every phone's result; each fake screen is read by its own task
  (`Screen`). `--stop-at <phase>` leaves the game in a phase to look at the pages;
  `--lazy N` adds phones that never read. Run it on the host, as host commands count only
  from localhost.
- `content/categories.py` (`CATEGORIES`: 6 tiers, original vector robots in
  `static/img/tiers/`) and `content/questions.py` (`QUESTIONS`: 10 questions, each with a
  checked `source`). Pixel-art images in `static/img/` (SVGs; any other file is drawn as a photo: `imageClass` / `questionImage` in `common.js`).
  Ruff's `RUF012` is off: declarative classes hold dict literals.

## Tests

- `tests/` mirrors the source folders, one test file per source file with logic
  (`model/quiz.py` → `tests/model/test_quiz.py`).
- Written with `unittest`, run with `pytest`: one `TestCase` per file, named after the class
  (`TestQuiz`) or, for function-only files, after the file. At least one
  `test_<method>_<case>` per public method or function; `self.subTest` for repeated cases.
- Data-only files are not tested beyond checks for hand-editing mistakes (e.g. exactly one
  correct answer per question).
- Endless loops and CLI `main()`s are not unit-tested. Async code uses
  `IsolatedAsyncioTestCase`. Model tests pass `now` as plain numbers; services take a fake
  clock. Fakes sit next to their tests; controllers are tested with FastAPI's `TestClient`.
- Test helpers are imported by bare module name (`from sample_quiz import ...`), as pytest
  puts the test folder on the path; give them unique names. `tests/model/sample_quiz.py`
  is a small quiz (6 tiers, 4 questions, `answers_scoring(n)`) for the model tests;
  `tests/services/fake_socket.py` records what the server sends (`broken` / `stalled`
  for a closed socket or one that never finishes a send). Controller tests use
  FastAPI's `TestClient` (needs `httpx2`), which connects as `"testclient"`.

## Running

```
uv run quiz-server   # --host 0.0.0.0 --port 8765 --public-url --results-dir results
uv run pytest
uv run ruff check . && uv run ruff format --check .   # line length 100, rules I/UP/B
uv run mypy                           # strict, on src/, tests/ and simulate.py
uv run python simulate.py --players 12   # with the server running
```

Results will be saved under `results/` (gitignored).
