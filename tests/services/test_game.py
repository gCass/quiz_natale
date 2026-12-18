import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from typing import Any
from unittest import mock

from fake_socket import FakeSocket

from quiz_natale.content.categories import CATEGORIES
from quiz_natale.content.questions import QUESTIONS
from quiz_natale.model.quiz import Quiz
from quiz_natale.services.game import Game
from quiz_natale.services.hub import REPLACED, STALLED, Hub


class TestGame(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.tokens = iter(f"tok{i}" for i in range(100))
        self.game = Game(
            Quiz(QUESTIONS[:2], CATEGORIES),
            Hub(),
            Path(self.dir.name),
            "http://host:8765/play",
            clock=lambda: datetime(2026, 12, 20, 21, 30, 5),
            new_token=lambda: next(self.tokens),
        )
        self.tv = FakeSocket()
        self.guest_tv = FakeSocket()

    def tearDown(self) -> None:
        self.dir.cleanup()

    async def join(self, name: str) -> FakeSocket:
        page = FakeSocket()
        await self.game.page_message(page, {"type": "join", "name": name})
        return page

    async def host(self, kind: str, **fields: Any) -> None:
        await self.game.host_command(self.tv, {"type": kind, **fields})

    async def play_to_the_end(self) -> FakeSocket:
        """Ann answers 0 to both questions; returns her page at the start of the reveal."""
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        await self.host("advance")
        for q in range(2):
            await self.game.page_message(page, {"type": "answer", "question": q, "answer": 0})
            await self.host("advance")
            await self.host("advance")
        return page

    async def test_add_viewer_sends_the_state(self) -> None:
        await self.game.add_viewer(self.tv, True)
        state = self.tv.last("view_state")
        self.assertEqual((state["phase"], state["host"]), ("lobby", True))
        self.assertEqual(state["join_url"], "http://host:8765/play")
        self.assertEqual([c["name"] for c in state["categories"]], [c.name for c in CATEGORIES])

    async def test_remove_viewer(self) -> None:
        await self.game.add_viewer(self.tv, True)
        self.game.remove_viewer(self.tv)
        self.assertEqual(self.game.hub.viewers, [])

    async def test_host_command_refused_from_a_guest_tv(self) -> None:
        await self.game.add_viewer(self.guest_tv, False)
        await self.join("Ann")
        await self.game.host_command(self.guest_tv, {"type": "advance"})
        self.assertEqual(self.game.quiz.phase, "lobby")
        self.assertIn("host", self.guest_tv.last("error")["message"])

    async def test_host_command_advance_pushes_to_everyone(self) -> None:
        await self.game.add_viewer(self.tv, True)
        await self.game.add_viewer(self.guest_tv, False)
        page = await self.join("Ann")
        await self.host("advance")
        self.assertEqual(self.tv.last("view_state")["question"]["index"], 0)
        self.assertFalse(self.guest_tv.last("view_state")["host"])
        self.assertEqual(page.last("player_state")["phase"], "open")

    async def test_host_command_errors_go_back_to_the_tv(self) -> None:
        await self.game.add_viewer(self.tv, True)
        await self.host("advance")  # no players
        self.assertIn("almeno", self.tv.last("error")["message"])
        await self.host("dance")
        self.assertIn("sconosciuto", self.tv.last("error")["message"])

    async def test_host_command_remove_sends_the_page_back(self) -> None:
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        await self.host("remove", name="Ann")
        self.assertEqual(self.game.quiz.players, {})
        self.assertEqual(page.sent[-2], {"type": "removed"})
        self.assertIsNone(page.last("player_state")["me"])
        self.assertEqual(self.tv.last("view_state")["players"], [])

    async def test_host_command_advance_saves_the_results(self) -> None:
        await self.play_to_the_end()
        path = Path(self.dir.name) / "20261220-213005.json"
        report = json.loads(path.read_text())
        self.assertEqual(report["leaderboard"][0]["name"], "Ann")
        self.assertEqual(self.tv.last("view_state")["results_file"], str(path))

    async def test_host_command_advance_keeps_results_of_the_same_second(self) -> None:
        await self.play_to_the_end()
        await self.host("new_game")
        for _ in range(5):  # start, close and open the questions unanswered, then results
            await self.host("advance")
        names = sorted(p.name for p in Path(self.dir.name).iterdir())
        self.assertEqual(names, ["20261220-213005-2.json", "20261220-213005.json"])

    async def test_host_command_new_game(self) -> None:
        await self.play_to_the_end()
        await self.host("new_game")
        self.assertEqual(self.game.quiz.phase, "lobby")
        self.assertIsNone(self.game.results_file)

    async def test_page_message_join_gives_a_token(self) -> None:
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        self.assertEqual(page.sent[0], {"type": "joined", "token": "tok0"})
        self.assertEqual(page.last("player_state")["me"], {"name": "Ann"})
        self.assertEqual(
            self.tv.last("view_state")["players"],
            [{"name": "Ann", "connected": True, "answered": False}],
        )

    async def test_page_message_join_refused(self) -> None:
        page = await self.join("Ann")
        await self.game.page_message(page, {"type": "join", "name": "Bob"})
        self.assertIn("già in gioco", page.last("error")["message"])
        other = await self.join("ann")
        self.assertIn("Nome già usato", other.last("error")["message"])
        bad = await self.join(None)  # type: ignore[arg-type]
        self.assertIn("nome", bad.last("error")["message"])

    async def test_page_message_hello_with_a_known_token(self) -> None:
        old = await self.join("Ann")
        await self.game.add_viewer(self.tv, True)
        new = FakeSocket()
        await self.game.page_message(new, {"type": "hello", "token": "tok0"})
        self.assertEqual(old.closed, REPLACED)
        self.assertEqual(new.last("player_state")["me"], {"name": "Ann"})
        self.assertIs(self.game.hub.pages["tok0"], new)

    async def test_page_message_hello_with_an_unknown_token(self) -> None:
        page = FakeSocket()
        await self.game.page_message(page, {"type": "hello", "token": "old"})
        state = page.last("player_state")
        self.assertIsNone(state["me"])
        self.assertTrue(state["forget"])
        await self.game.page_message(page, {"type": "hello", "token": None})
        self.assertFalse(page.last("player_state")["forget"])

    async def test_page_message_answer(self) -> None:
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        await self.join("Bob")
        await self.host("advance")
        await self.game.page_message(page, {"type": "answer", "question": 0, "answer": 2})
        self.assertEqual(page.last("player_state")["my_answer"], 2)
        self.assertEqual(self.tv.last("view_state")["missing"], ["Bob"])
        await self.host("advance")
        self.assertEqual(self.tv.last("view_state")["counts"], [0, 0, 1, 0])

    async def test_page_message_answer_refused(self) -> None:
        page = await self.join("Ann")
        stranger = FakeSocket()
        cases: dict[str, tuple[FakeSocket, dict[str, Any]]] = {
            "not joined": (stranger, {"question": 0, "answer": 0}),
            "not ints": (page, {"question": "0", "answer": 0}),
            "lobby": (page, {"question": 0, "answer": 0}),
        }
        for case, (socket, fields) in cases.items():
            with self.subTest(case):
                await self.game.page_message(socket, {"type": "answer", **fields})
                self.assertEqual(socket.sent[-1]["type"], "error")

    async def test_page_message_unknown(self) -> None:
        page = FakeSocket()
        await self.game.page_message(page, {"type": "dance"})
        self.assertEqual(page.last("error")["message"], "Messaggio sconosciuto")

    async def test_page_closed_marks_the_player_away(self) -> None:
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        await self.game.page_closed(page)
        self.assertFalse(self.tv.last("view_state")["players"][0]["connected"])

    async def test_push_skips_a_broken_page(self) -> None:
        await self.join("Ann")
        self.game.hub.bind_page("tok0", FakeSocket(broken=True))
        await self.game.push()  # no exception

    async def test_push_does_not_wait_for_a_stalled_page(self) -> None:
        await self.game.add_viewer(self.tv, True)
        ann = await self.join("Ann")
        stalled = FakeSocket(stalled=True)
        with mock.patch("quiz_natale.services.hub.SEND_TIMEOUT", 0.01):
            await self.game.page_message(stalled, {"type": "join", "name": "Bob"})
            await self.host("advance")
        self.assertEqual(stalled.closed, STALLED)
        self.assertEqual(ann.last("player_state")["phase"], "open")
        self.assertEqual(self.tv.last("view_state")["phase"], "open")

    async def test_view_state_closed_marks_the_correct_answer(self) -> None:
        await self.game.add_viewer(self.tv, True)
        page = await self.join("Ann")
        await self.host("advance")
        self.assertIsNone(self.tv.last("view_state")["correct"])
        self.assertIsNone(page.last("player_state")["correct"])
        await self.host("advance")
        correct = QUESTIONS[0].correct()
        self.assertEqual(self.tv.last("view_state")["correct"], correct)
        self.assertEqual(page.last("player_state")["correct"], correct)

    async def test_view_state_podium_then_leaderboard(self) -> None:
        await self.play_to_the_end()
        slide = self.tv.last("view_state")["slide"]
        self.assertEqual(
            (slide["category"], slide["index"], slide["total"]), (CATEGORIES[0].name, 0, 1)
        )
        self.assertEqual(
            slide["players"],
            [
                {
                    "name": "Ann",
                    "score": 0,
                    "position": 1,
                    "category": CATEGORIES[0].name,
                    "total": 2,
                    "players": 1,
                }
            ],
        )
        self.assertIsNone(self.tv.last("view_state")["leaderboard"])
        await self.host("advance")
        state = self.tv.last("view_state")
        self.assertIsNone(state["slide"])
        self.assertEqual([r["name"] for r in state["leaderboard"]], ["Ann"])

    async def test_view_state_hides_the_results_file_from_guests(self) -> None:
        await self.play_to_the_end()
        self.assertIsNone(self.game.view_state(False)["results_file"])

    async def test_player_state_result_only_with_the_leaderboard(self) -> None:
        page = await self.play_to_the_end()
        state = page.last("player_state")
        self.assertIsNone(state["result"])
        self.assertIsNone(state["categories"])
        self.assertFalse(state["can_join"])
        await self.host("advance")
        state = page.last("player_state")
        self.assertEqual((state["result"]["name"], state["result"]["position"]), ("Ann", 1))
        self.assertEqual(len(state["categories"]), len(CATEGORIES))

    async def test_player_state_before_joining(self) -> None:
        state = self.game.player_state(None)
        self.assertIsNone(state["me"])
        self.assertTrue(state["can_join"])
