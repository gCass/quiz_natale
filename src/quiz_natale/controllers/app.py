"""The FastAPI app and the `quiz-server` command."""

import argparse
import io
import socket
from pathlib import Path

import segno
import uvicorn
from fastapi import FastAPI, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from quiz_natale.content.categories import CATEGORIES
from quiz_natale.content.questions import QUESTIONS
from quiz_natale.controllers import play_socket, view_socket
from quiz_natale.model.quiz import Quiz
from quiz_natale.services.game import Game
from quiz_natale.services.hub import Hub

STATIC = Path(__file__).parent.parent / "static"
LOCALHOST = frozenset({"127.0.0.1", "::1"})


def create_app(
    results_dir: Path, public_url: str, host_addresses: frozenset[str] = LOCALHOST
) -> FastAPI:
    """The app with a fresh game. Host commands are accepted only from `host_addresses`."""
    app = FastAPI(title="Viaggiando con gli LLM")
    join_url = f"{public_url.rstrip('/')}/play"
    app.state.game = Game(Quiz(QUESTIONS, CATEGORIES), Hub(), results_dir, join_url)
    app.state.host_addresses = host_addresses
    app.mount("/static", StaticFiles(directory=STATIC), name="static")
    app.include_router(view_socket.router)
    app.include_router(play_socket.router)

    @app.get("/")
    async def viewer() -> FileResponse:
        return FileResponse(STATIC / "viewer.html")

    @app.get("/play")
    async def player() -> FileResponse:
        return FileResponse(STATIC / "player.html")

    @app.get("/qr.svg")
    async def qr() -> Response:
        buffer = io.BytesIO()
        segno.make(join_url, error="m").save(
            buffer, kind="svg", scale=10, border=2, dark="#0f172a", light="#ffffff"
        )
        return Response(buffer.getvalue(), media_type="image/svg+xml")

    return app


def lan_ip() -> str:
    """This machine's address on the local network (no packet is sent)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        try:
            probe.connect(("10.255.255.255", 1))
            return str(probe.getsockname()[0])
        except OSError:
            return "127.0.0.1"


def main() -> None:
    parser = argparse.ArgumentParser(description="Viaggiando con gli LLM: the host's server.")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--public-url", help="URL phones use; default http://<LAN IP>:<port>")
    parser.add_argument("--results-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    public_url = args.public_url or f"http://{lan_ip()}:{args.port}"
    print(f"TV: http://localhost:{args.port}/   Players: {public_url}/play")
    uvicorn.run(create_app(args.results_dir, public_url), host=args.host, port=args.port)
