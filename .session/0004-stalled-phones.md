# 0004 — Stalled phones and the 50-player check

_Date: 2026-12-12 · Status: accepted_

Decisions Claude took on its own while checking the capacity in `SPECS.md` §3 (about 50
phones).

## 1. A send that takes more than 2 s closes that page

**Problem.** A 50-player run of `simulate.py` took 80 s. The server was fast (50 answers
pushed to every screen in 0.17 s); the fake phones read their messages one at a time, their
client queue filled, and the server's `await send_json` waited for them. A real phone left
in the background can do the same: if it keeps the connection but stops reading, one push
waits on it and every other screen waits too.

**Decision.** `Hub.send` gives each send `SEND_TIMEOUT` = 2 s. On timeout it closes the
page with code 4001 (`STALLED`); the page's handler then marks the player away, and the page
reconnects by itself (it stops only on 4000) and gets the whole state.

**Why.** One bad phone costs at most 2 s once, instead of freezing the party. Rejected:
a per-socket outbox task that coalesces states. It removes even the 2 s, but adds a task
per socket and asynchronous sends to every test, for a case the timeout already bounds.

## 2. `simulate.py` reads like real pages, and can add lazy phones

**Problem.** The simulation itself caused the stall, and nothing checked the stalled case
end to end.

**Decision.** Every fake screen is read by its own task (`Screen`); the script waits for
states, not for message counts. `--lazy N` adds N phones that join and never read. The game
must still finish. On localhost the kernel buffers a whole game (about 1 MB per phone), so
the 2 s timeout rarely fires there; the unit tests (`FakeSocket(stalled=True)`) cover it.

**Why.** A 50-player game now takes about 1.5 s, also with lazy phones. Forcing a stall on
localhost (tiny receive buffers) did not work reliably, and an unreliable check is worse
than a clear note.

## 3. Phones get the categories only with their card

**Problem.** Every `player_state` carried all categories with their avatars, about 1.5 KB,
on every push, though a phone draws them only for its card.

**Decision.** `player_state["categories"]` is `None` until the card is revealed.

**Why.** With 50 players each answer pushes 50 states; smaller states fill a stalled
phone's buffer later and cost less on the Wi-Fi.

## 4. Results files are never overwritten

**Problem.** Two games that end in the same second got the same file name; the second
overwrote the first (seen in back-to-back simulations).

**Decision.** If `results/<stamp>.json` exists, the next one is `<stamp>-2.json`, then
`-3`, and so on.

**Why.** The results are what the gifts depend on; losing one is never right.
