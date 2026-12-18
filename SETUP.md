# Setup guide (host)

Everything runs on the host's laptop. Players need only a phone with a browser on the same
Wi-Fi. No internet is needed during the game.

## Once

1. Install [`uv`](https://docs.astral.sh/uv/) and clone this repository.
2. `uv sync`
3. Open the port for the phones (Linux with `ufw`): `sudo ufw allow 8765/tcp`

## Edit the quiz

- Tiers: `src/quiz_natale/content/categories.py`. Name, description, emoji and the 16×16
  pixel-art avatar (one character per pixel, `.` transparent, colours in `palette`).
  `CATEGORIES` sets the order: 1st, 2nd, 3rd place, then the groups after the podium.
- Questions: `src/quiz_natale/content/questions.py`. 2–4 answers, exactly one with
  `correct=True` (true/false: "Vero" and "Falso"), and `source`, the paper for your slides.
  `QUESTIONS` sets the order.
- Images: put files in `src/quiz_natale/static/img/` and write their name in `image=`.
  Keep them small (a few hundred KB): every phone downloads them.
- Check: `uv run pytest`. The content tests catch questions without exactly one correct
  answer or without a source, and missing images.

## A few days before: test the Wi-Fi

1. Connect the laptop to the party Wi-Fi and run `uv run quiz-server`.
2. On the laptop open `http://localhost:8765/`. Scan the QR code with a phone on the same
   Wi-Fi and join.
3. If the phone cannot open the page, the network isolates devices (common on guest
   networks): use another network, or the laptop's or a phone's hotspot.
4. Optional, on the laptop: `uv run python simulate.py --players 30` plays a full game with
   30 fake phones and checks the results file. Then press **Nuova partita** and remove the
   fake players.

## On the night

1. `uv run quiz-server`. It prints the TV and player URLs. If the QR code shows the wrong
   address (several network cards), pass it: `--public-url http://192.168.1.18:8765`.
2. Open `http://localhost:8765/` on the laptop and put it full screen on the TV (F11). Only
   this page, opened on `localhost`, has the host buttons.
3. Guests scan the QR code and pick a name. Remove joke names with **×** in the lobby.
4. **Inizia**, then **Avanti** (or Space / →) for everything: close a question (the TV
   marks the correct answer), open the next one, move the podium (3rd, 2nd, 1st) and show
   the leaderboard. After closing a question, show its paper on your other presentation,
   then come back to the game.
5. At the end the results are in `results/<date-time>.json`: the leaderboard with every
   player's answers, and the questions with their correct answer and source.

## Problems

| Problem | Fix |
|---|---|
| A phone shows "Riconnessione…" | It reconnects by itself every 2 s; the player keeps their place. |
| "Aperta altrove" on a phone | The same player opened the game elsewhere; **Gioca qui** takes it back. |
| No buttons on the TV | The TV page is not opened on `localhost` on the laptop. |
| Server stopped mid-game | The game is lost (no recovery); restart and play again. |
