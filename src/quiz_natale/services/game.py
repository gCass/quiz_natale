import json
import secrets
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from quiz_natale.model.quiz import Quiz
from quiz_natale.model.quiz_error import QuizError
from quiz_natale.services.hub import REPLACED, Hub
from quiz_natale.services.socket import Socket


def _new_token() -> str:
    return secrets.token_urlsafe(16)


class Game:
    """The quiz living in the server: applies the TV's and the phones' messages to the
    `Quiz`, then sends the whole state to every screen (`SPECS.md` §1–3).

    Every handler changes state before its first `await`.
    """

    def __init__(
        self,
        quiz: Quiz,
        hub: Hub,
        results_dir: Path,
        join_url: str,
        clock: Callable[[], datetime] = datetime.now,
        new_token: Callable[[], str] = _new_token,
    ) -> None:
        self.quiz = quiz
        self.hub = hub
        self.results_dir = results_dir
        self.join_url = join_url
        self.clock = clock
        self.new_token = new_token
        self.results_file: Path | None = None

    # TV

    async def add_viewer(self, socket: Socket, host: bool) -> None:
        self.hub.add_viewer(socket, host)
        await self.hub.send(socket, self.view_state(host))

    def remove_viewer(self, socket: Socket) -> None:
        self.hub.remove_viewer(socket)

    async def host_command(self, socket: Socket, message: dict[str, Any]) -> None:
        """`advance`, `remove` (`name`) and `new_game`, from the host's TV only."""
        if not self.hub.is_host(socket):
            await self.hub.send(socket, _error("Solo l'host può guidare il gioco"))
            return
        try:
            removed = self._apply(message)
        except QuizError as error:
            await self.hub.send(socket, _error(str(error)))
            return
        if removed is not None:
            await self.hub.send(removed, {"type": "removed"})
            await self.hub.send(removed, self.player_state(None))
        await self.push()

    def _apply(self, message: dict[str, Any]) -> Socket | None:
        """Apply one host command. Returns the page of a removed player, if any."""
        kind = message.get("type")
        if kind == "advance":
            had_results = self.quiz.results is not None
            self.quiz.advance()
            if not had_results and self.quiz.results is not None:
                self._save()
            return None
        if kind == "remove":
            player = self.quiz.remove(str(message.get("name")))
            return self.hub.unbind_token(player.token)
        if kind == "new_game":
            self.quiz.new_game()
            self.results_file = None
            return None
        raise QuizError("Comando sconosciuto")

    # Phones

    async def page_message(self, socket: Socket, message: dict[str, Any]) -> None:
        """`hello` (`token` or null), `join` (`name`), `answer` (`question`, `answer`)."""
        kind = message.get("type")
        if kind == "hello":
            await self._hello(socket, message.get("token"))
            return
        if kind == "join":
            await self._join(socket, message.get("name"))
            return
        if kind == "answer":
            await self._answer(socket, message.get("question"), message.get("answer"))
            return
        await self.hub.send(socket, _error("Messaggio sconosciuto"))

    async def page_closed(self, socket: Socket) -> None:
        if self.hub.unbind_page(socket) is not None:
            await self._push_viewers()

    async def _hello(self, socket: Socket, token: object) -> None:
        player = self.quiz.by_token(token) if isinstance(token, str) else None
        if player is None:
            await self.hub.send(socket, {**self.player_state(None), "forget": token is not None})
            return
        old = self.hub.bind_page(player.token, socket)
        if old is not None:
            await self.hub.close(old, REPLACED)
        await self.hub.send(socket, self.player_state(player.token))
        await self._push_viewers()

    async def _join(self, socket: Socket, name: object) -> None:
        if self.hub.token_of(socket) is not None:
            await self.hub.send(socket, _error("Sei già in gioco"))
            return
        token = self.new_token()
        try:
            self.quiz.join(name if isinstance(name, str) else "", token)
        except QuizError as error:
            await self.hub.send(socket, _error(str(error)))
            return
        self.hub.bind_page(token, socket)
        await self.hub.send(socket, {"type": "joined", "token": token})
        await self.push()

    async def _answer(self, socket: Socket, question: object, answer: object) -> None:
        token = self.hub.token_of(socket)
        if token is None or not isinstance(question, int) or not isinstance(answer, int):
            await self.hub.send(socket, _error("Risposta non valida"))
            return
        try:
            self.quiz.answer(token, question, answer)
        except QuizError as error:
            await self.hub.send(socket, _error(str(error)))
            return
        await self.push()

    # Sending

    async def push(self) -> None:
        """Send the state to every TV and every player page."""
        pages = list(self.hub.pages.items())
        await self._push_viewers()
        for token, socket in pages:
            await self.hub.send(socket, self.player_state(token))

    async def _push_viewers(self) -> None:
        viewers = list(self.hub.viewers)
        states = {host: self.view_state(host) for host in (False, True)}
        for socket, host in viewers:
            await self.hub.send(socket, states[host])

    def _save(self) -> None:
        self.results_dir.mkdir(parents=True, exist_ok=True)
        stamp = f"{self.clock():%Y%m%d-%H%M%S}"
        path = self.results_dir / f"{stamp}.json"
        copy = 2
        while path.exists():  # two games ended in the same second: keep both
            path = self.results_dir / f"{stamp}-{copy}.json"
            copy += 1
        path.write_text(json.dumps(self.quiz.report(), ensure_ascii=False, indent=2) + "\n")
        self.results_file = path

    # State

    def view_state(self, host: bool) -> dict[str, Any]:
        """Everything the TV draws: the podium one place at a time, then the leaderboard."""
        quiz = self.quiz
        answering = quiz.phase in ("open", "closed")
        closed = quiz.phase == "closed"
        state: dict[str, Any] = {
            "type": "view_state",
            "host": host,
            "phase": quiz.phase,
            "join_url": self.join_url,
            "categories": [c.describe() for c in quiz.categories],
            "players": [
                {
                    "name": name,
                    "connected": self.hub.connected(player.token),
                    "answered": answering and quiz.question in player.answers,
                }
                for name, player in quiz.players.items()
            ],
            "question": self._question() if answering else None,
            "counts": quiz.counts() if closed else None,
            "correct": quiz.questions[quiz.question].correct() if closed else None,
            "missing": quiz.missing() if quiz.phase == "open" else None,
            "slide": None,
            "leaderboard": None,
            "results_file": str(self.results_file) if host and self.results_file else None,
        }
        if quiz.phase == "reveal" and quiz.results is not None:
            category = quiz.slides[quiz.slide]
            state["slide"] = {
                "category": category,
                "index": quiz.slide,
                "total": len(quiz.slides),
                "players": [self._result(p) for p in quiz.results.members(category)],
            }
        if quiz.phase == "summary" and quiz.results is not None:
            state["leaderboard"] = [self._result(name) for name in quiz.results.players]
        return state

    def player_state(self, token: str | None) -> dict[str, Any]:
        """Everything one phone draws; `me` is None before the player joins. The player's
        result comes only once the leaderboard is on the TV."""
        quiz = self.quiz
        player = quiz.by_token(token) if token else None
        answering = quiz.phase in ("open", "closed")
        closed = quiz.phase == "closed"
        state: dict[str, Any] = {
            "type": "player_state",
            "phase": quiz.phase,
            "me": None,
            "can_join": quiz.phase not in ("reveal", "summary"),
            "question": self._question() if answering else None,
            "my_answer": None,
            "correct": quiz.questions[quiz.question].correct() if closed else None,
            "result": None,
            "categories": None,
        }
        if player is None:
            return state
        state["me"] = {"name": player.name}
        state["my_answer"] = player.answers.get(quiz.question) if answering else None
        if quiz.phase == "summary" and quiz.results is not None:
            state["result"] = self._result(player.name)
            state["categories"] = [c.describe() for c in quiz.categories]  # to draw it
        return state

    def _question(self) -> dict[str, Any]:
        quiz = self.quiz
        return {
            **quiz.questions[quiz.question].describe(),
            "index": quiz.question,
            "total": len(quiz.questions),
        }

    def _result(self, name: str) -> dict[str, Any]:
        """A player's result: score out of the questions, position out of the players, tier."""
        assert self.quiz.results is not None
        return {
            **self.quiz.results.players[name].to_dict(),
            "total": len(self.quiz.questions),
            "players": len(self.quiz.results.players),
        }


def _error(message: str) -> dict[str, Any]:
    return {"type": "error", "message": message}
