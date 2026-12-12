"""Plays a full game against a running `quiz-server` with fake phones (`SPECS.md` §8).

Run it on the host (host commands count only from localhost):

    uv run python simulate.py --players 12
    uv run python simulate.py --players 6 --stop-at closed   # leave the game at a phase

It joins N players, answers every question at random (fixed seed), drives the TV through
the reveal, and checks the results file. With `--stop-at` it stops as soon as the game
reaches that phase, so the pages can be looked at in that state.
"""

import argparse
import asyncio
import json
import random
import sys
from pathlib import Path
from typing import Any

from websockets.asyncio.client import ClientConnection, connect

NAMES = [
    "Aiko", "Bruno", "Chiara", "Dario", "Elena", "Fabio", "Giulia", "Hiro", "Irene", "Kenji",
    "Luca", "Marta", "Nico", "Olga", "Paolo", "Rita", "Sara", "Tomo", "Ugo", "Vera",
]  # fmt: skip


async def receive(socket: ClientConnection, kind: str) -> dict[str, Any]:
    """Wait for the next message of this type, skipping the others."""
    while True:
        message: dict[str, Any] = json.loads(await socket.recv())
        if message["type"] == "error":
            raise RuntimeError(message["message"])
        if message["type"] == kind:
            return message


async def drain(socket: ClientConnection) -> dict[str, Any] | None:
    """The newest message waiting on a socket, or None."""
    last = None
    while True:
        try:
            last = json.loads(await asyncio.wait_for(socket.recv(), 0.05))
        except TimeoutError:
            return last


async def advance(tv: ClientConnection) -> dict[str, Any]:
    await tv.send(json.dumps({"type": "advance"}))
    return await receive(tv, "view_state")


async def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default="ws://127.0.0.1:8765")
    parser.add_argument("--players", type=int, default=8)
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

    async with connect(f"{args.url}/ws/view") as tv:
        state = await receive(tv, "view_state")
        if not state["host"]:
            print("The TV socket is not the host: run this on the server's machine.")
            return 1
        if state["phase"] != "lobby":
            await tv.send(json.dumps({"type": "new_game"}))
            state = await receive(tv, "view_state")
        for player in state["players"]:  # start clean: drop the last game's players
            await tv.send(json.dumps({"type": "remove", "name": player["name"]}))
            await receive(tv, "view_state")
        phones = [await connect(f"{args.url}/ws/play") for _ in names]
        for phone, name in zip(phones, names, strict=True):
            await phone.send(json.dumps({"type": "join", "name": name}))
            await receive(phone, "joined")
        await drain(tv)
        if args.stop_at == "lobby":
            return await finish(phones, "lobby")

        state = await advance(tv)
        while state["phase"] == "open":
            question = state["question"]
            for phone in phones:
                await drain(phone)
                answer = rng.randrange(len(question["answers"]))
                await phone.send(
                    json.dumps({"type": "answer", "question": question["index"], "answer": answer})
                )
            for _ in phones:
                await receive(tv, "view_state")
            if args.stop_at == "open":
                return await finish(phones, "open")
            state = await advance(tv)
            assert sum(state["counts"]) == len(phones), state["counts"]
            if args.stop_at == "closed":
                return await finish(phones, "closed")
            state = await advance(tv)

        shown = 1
        while state["phase"] == "reveal":
            if args.stop_at == "reveal" and shown >= args.reveal_steps:
                return await finish(phones, "reveal")
            state = await advance(tv)
            shown += 1

        assert state["phase"] == "summary", state["phase"]
        members = sum(len(group["members"]) for group in state["summary"])
        assert members == len(names), (members, len(names))
        path = Path(state["results_file"])
        report = json.loads(path.read_text())
        assert {p["name"] for p in report["players"]} == set(names)
        print(f"OK: {len(names)} players, results in {path}")
        for group in state["summary"]:
            print(f"  {group['category']}: {', '.join(m['name'] for m in group['members'])}")
        return await finish(phones, "summary")


async def finish(phones: list[ClientConnection], phase: str) -> int:
    for phone in phones:
        await phone.close()
    print(f"Stopped at {phase}.")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
