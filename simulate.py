"""Plays a full game against a running `quiz-server` with fake phones (`SPECS.md` §8).

Run it on the host (host commands count only from localhost):

    uv run python simulate.py --players 12
    uv run python simulate.py --players 6 --stop-at closed   # leave the game at a phase
    uv run python simulate.py --players 30 --lazy 2   # 2 more phones that never read

It joins N players, answers every question at random (fixed seed), drives the TV through
the podium to the leaderboard, and checks the results file and every phone's result. With `--stop-at` it stops as soon as the game
reaches that phase, so the pages can be looked at in that state. With `--lazy` some phones
join and then never read, like a browser left in the background: the game must still finish.
(On localhost the kernel buffers a whole game, so the server's 2 s send timeout rarely
fires here; `tests/services` covers it.)
"""

import argparse
import asyncio
import json
import random
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

from websockets.asyncio.client import ClientConnection, connect

NAMES = [
    "Aiko", "Bruno", "Chiara", "Dario", "Elena", "Fabio", "Giulia", "Hiro", "Irene", "Kenji",
    "Luca", "Marta", "Nico", "Olga", "Paolo", "Rita", "Sara", "Tomo", "Ugo", "Vera",
]  # fmt: skip


class Screen:
    """A socket read by its own task, as a real page does: the server never waits on it."""

    def __init__(self, socket: ClientConnection) -> None:
        self.socket = socket
        self.messages: list[dict[str, Any]] = []
        self.changed = asyncio.Condition()
        self.reader = asyncio.create_task(self._read())

    async def _read(self) -> None:
        async for raw in self.socket:
            async with self.changed:
                self.messages.append(json.loads(raw))
                self.changed.notify_all()

    def mark(self) -> int:
        """Where the next message will be: wait for messages after this point."""
        return len(self.messages)

    async def wait_for(
        self,
        kind: str,
        after: int = 0,
        check: Callable[[dict[str, Any]], bool] = lambda message: True,
    ) -> dict[str, Any]:
        """The first message of this type after `after` that passes `check`."""

        def found() -> dict[str, Any] | None:
            for message in self.messages[after:]:
                if message["type"] == "error":
                    raise RuntimeError(message["message"])
                if message["type"] == kind and check(message):
                    return message
            return None

        async with self.changed:
            await asyncio.wait_for(self.changed.wait_for(lambda: found() is not None), 10)
        message = found()
        assert message is not None
        return message

    async def send(self, message: dict[str, Any]) -> int:
        """Send a message; returns the mark to wait for its answer."""
        mark = self.mark()
        await self.socket.send(json.dumps(message))
        return mark

    async def close(self) -> None:
        await self.socket.close()
        self.reader.cancel()


async def lazy_phone(url: str) -> ClientConnection:
    """A phone that never reads after joining, like a browser left in the background."""
    return await connect(f"{url}/ws/play", max_queue=1)


async def command(tv: Screen, kind: str, **fields: Any) -> dict[str, Any]:
    """Send a host command and return the TV state that follows it."""
    mark = await tv.send({"type": kind, **fields})
    return await tv.wait_for("view_state", mark)


async def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default="ws://127.0.0.1:8765")
    parser.add_argument("--players", type=int, default=8)
    parser.add_argument("--lazy", type=int, default=0, help="extra phones that never read")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--stop-at", choices=["lobby", "open", "closed", "reveal", "summary"])
    parser.add_argument(
        "--reveal-steps", type=int, default=1, help="slides to show with --stop-at reveal"
    )
    args = parser.parse_args()
    rng = random.Random(args.seed)
    names = [
        NAMES[i % len(NAMES)] + ("" if i < len(NAMES) else str(i)) for i in range(args.players)
    ]

    tv = Screen(await connect(f"{args.url}/ws/view"))
    state = await tv.wait_for("view_state")
    if not state["host"]:
        print("The TV socket is not the host: run this on the server's machine.")
        return 1
    if state["phase"] != "lobby":
        state = await command(tv, "new_game")
    for player in state["players"]:  # start clean: drop the last game's players
        state = await command(tv, "remove", name=player["name"])

    phones = [Screen(await connect(f"{args.url}/ws/play")) for _ in names]
    mark = tv.mark()
    for phone, name in zip(phones, names, strict=True):
        await phone.wait_for("joined", await phone.send({"type": "join", "name": name}))
    lazy = [await lazy_phone(args.url) for _ in range(args.lazy)]
    for i, sleeper in enumerate(lazy):
        await sleeper.send(json.dumps({"type": "join", "name": f"Pigro{i}"}))
    everyone = len(names) + len(lazy)
    await tv.wait_for("view_state", mark, lambda m: len(m["players"]) == everyone)
    if args.stop_at == "lobby":
        return await finish(tv, phones, "lobby")

    state = await command(tv, "advance")
    while state["phase"] == "open":
        question = state["question"]
        mark = tv.mark()
        for phone in phones:
            answer = rng.randrange(len(question["answers"]))
            await phone.send({"type": "answer", "question": question["index"], "answer": answer})
        await tv.wait_for(
            "view_state", mark, lambda m: all(n.startswith("Pigro") for n in m["missing"])
        )
        if args.stop_at == "open":
            return await finish(tv, phones, "open")
        state = await command(tv, "advance")
        assert sum(state["counts"]) == len(phones), state["counts"]
        assert 0 <= state["correct"] < len(question["answers"]), state["correct"]
        if args.stop_at == "closed":
            return await finish(tv, phones, "closed")
        state = await command(tv, "advance")

    shown = 1
    while state["phase"] == "reveal":
        if args.stop_at == "reveal" and shown >= args.reveal_steps:
            return await finish(tv, phones, "reveal")
        state = await command(tv, "advance")
        shown += 1

    assert state["phase"] == "summary", state["phase"]
    board = state["leaderboard"]
    assert len(board) == everyone, (len(board), everyone)
    assert [r["position"] for r in board] == sorted(r["position"] for r in board), board
    path = Path(state["results_file"])
    report = json.loads(path.read_text())
    assert set(names) <= {p["name"] for p in report["leaderboard"]}
    for phone in phones:  # every phone ends on its own result
        await phone.wait_for("player_state", 0, lambda m: m["result"] is not None)
    print(f"OK: {len(names)} players, {len(lazy)} lazy, results in {path}")
    for r in board:
        print(f"  {r['position']:>2}. {r['name']:<10} {r['score']}/{r['total']}  {r['category']}")
    return await finish(tv, phones, "summary")


async def finish(tv: Screen, phones: list[Screen], phase: str) -> int:
    for screen in [*phones, tv]:
        await screen.close()
    print(f"Stopped at {phase}.")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
