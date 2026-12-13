# Quiz di Natale

A party game for the Christmas party: guests scan a QR code on the TV, answer questions about
an imaginary trip to Japan on their phones, and get sorted into categories, with a ranking
inside each one. Status: R1 built (model, content, server, pages, simulation).

**Branch `game-settings/carbo-viaggio`**: the version for the host's 13 friends (gifts by
category and rank, `.session/0006-carbo-viaggio.md`). Only `content/` (and this note) differ
from `master`; generic changes go to `master` first, then `master` is merged in. Work here
goes through pull requests to this branch (`carbo/step-<n>-<name>`); CI runs on them.
A pull request that contains a merge from `master` is merged with a merge commit
(`gh pr merge --merge`), not squashed: a squash drops the link to `master`, and the next
merge from it conflicts again (`.session/0009-merge-commits.md`).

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

- Trunk-based. The trunk is `master` (remote `origin`, GitHub). Never commit directly to it.
- One short-lived branch per release step, or per sub-part when a step is big:
  `r<release>/step-<n>-<short-name>`, e.g. `r1/step-3-scoring`.
- Each branch goes into `master` through a pull request, squash-merged, then deleted.
- `master` always works: `ruff`, `mypy` and `pytest` green before every merge.
  GitHub Actions (`.github/workflows/checks.yml`) runs the same checks on every pull request
  to `master` and every push to it.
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

- `model/`: `Category` (optional `seats`, one per gift), `Question` (declarative bases with
  `describe()` for the pages; optional `image` and `caption`),
  `Answer` (text, points per category, image), `Player` (name, token, answers),
  `Scoreboard` (scores, exact `shares` of each category's maximum; places players one at a
  time, most affine first, in categories with seats left, then ranks by share →
  `Results` of `PlayerResult`, gap in rating points; `.session/0005-seats.md`), `Slide` (one
  reveal screen), `QuizError` (Italian message for the user), `types.py` (`Phase`,
  `SlideKind`). `Quiz` holds one game: `join` / `by_token` / `remove`,
  `start`, `answer`, `advance` (the host's **Avanti** for every phase), `new_game`, and
  reads `counts`, `missing`, `revealed`, `report` (the results file).
- `services/`: `Hub` (TV sockets with their host flag, player pages by token; a newer page
  of the same player closes the older with code 4000; `send` ignores closed sockets and
  closes a page whose send takes over `SEND_TIMEOUT` = 2 s with code 4001,
  `.session/0004-stalled-phones.md`),
  `Game` (applies host commands `advance` / `remove` / `new_game` and phone messages
  `hello` / `join` / `answer` to the `Quiz`, then `push()`es the whole state: `view_state`
  to every TV, `player_state` to every page; writes `results/<YYYYmmdd-HHMMSS>.json` when
  the results are computed, `-2`, `-3` … if the name exists). Phones get `categories`
  only with their card. `Socket` is the protocol both use.
- `controllers/`: `app.py` (`create_app(results_dir, public_url, host_addresses)`, pages at
  `/` and `/play`, `/static`, `/qr.svg` with `segno`, `lan_ip()`, `quiz-server`'s `main()`),
  `view_socket.py` (`/ws/view`; host = client address in `host_addresses`, default
  localhost), `play_socket.py` (`/ws/play`).
- `static/`: `viewer.html` (TV: lobby with QR and player chips, question with answer bars
  when closed, reveal slides, summary; host buttons and Space / → only when `host`),
  `player.html` (name, waiting, answers as buttons or image tiles, card; token and name in
  `localStorage`), shared `common.js` (`el`, pixel `avatar`, `TRAVELLER` lobby avatar,
  `radar`, `playerCard` (with "Ottiene il regalo #N" when the category has seats),
  `connect` with 2 s reconnect, stop on close code 4000) and
  `style.css`; the
  DotGothic16 font (OFL) in `static/fonts/`.
- `SETUP.md`: the host's guide (install, editing the quiz, Wi-Fi test, the night, problems).
- `simulate.py` (root): plays a full game against a running server with N fake phones and
  checks the results file and every phone's card; each fake screen is read by its own task
  (`Screen`). `--stop-at <phase>` leaves the game in a phase to look at the pages;
  `--lazy N` adds phones that never read. Run it on the host, as host commands count only
  from localhost.
- `content/categories.py` (`CATEGORIES`, avatars as 16×16 character grids, `seats`) and
  `content/questions.py` (`QUESTIONS`; on the friends' branch, answers use the
  `points(Tea=3, Lucky=1)` helper). Placeholder images in `static/img/` (pixel-art
  SVGs; any other file is drawn as a photo: `imageClass` / `questionImage` in `common.js`;
  on the friends' branch, Wikimedia Commons photos credited in `static/img/CREDITS.md`).
  Ruff's `RUF012` is off: declarative classes hold dict literals.

## Tests

- `tests/` mirrors the source folders, one test file per source file with logic
  (`model/quiz.py` → `tests/model/test_quiz.py`).
- Written with `unittest`, run with `pytest`: one `TestCase` per file, named after the class
  (`TestQuiz`) or, for function-only files, after the file. At least one
  `test_<method>_<case>` per public method or function; `self.subTest` for repeated cases.
- Data-only files are not tested beyond checks for hand-editing mistakes (e.g. every answer
  gives points to known categories).
- Endless loops and CLI `main()`s are not unit-tested. Async code uses
  `IsolatedAsyncioTestCase`. Model tests pass `now` as plain numbers; services take a fake
  clock. Fakes sit next to their tests; controllers are tested with FastAPI's `TestClient`.
- Test helpers are imported by bare module name (`from sample_quiz import ...`), as pytest
  puts the test folder on the path; give them unique names. `tests/model/sample_quiz.py`
  is a small quiz (3 categories, 2 questions) for the model tests;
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
