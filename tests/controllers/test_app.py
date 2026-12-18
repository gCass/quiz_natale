import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from quiz_natale.controllers.app import create_app, lan_ip


class TestApp(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        # TestClient connects as "testclient": make it the host.
        app = create_app(Path(self.dir.name), "http://10.0.0.5:8765/", frozenset({"testclient"}))
        self.client = TestClient(app)

    def tearDown(self) -> None:
        self.dir.cleanup()

    def test_create_app_serves_the_pages(self) -> None:
        for path, marker in {"/": b"/ws/view", "/play": b"/ws/play"}.items():
            with self.subTest(path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(marker, response.content)

    def test_create_app_serves_the_qr_code(self) -> None:
        response = self.client.get("/qr.svg")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["content-type"], "image/svg+xml")
        self.assertIn(b"<svg", response.content)

    def test_create_app_serves_images(self) -> None:
        self.assertEqual(self.client.get("/static/img/dadi.svg").status_code, 200)

    def test_create_app_plays_over_websockets(self) -> None:
        with (
            self.client.websocket_connect("/ws/view") as tv,
            self.client.websocket_connect("/ws/play") as phone,
        ):
            state = tv.receive_json()
            self.assertTrue(state["host"])
            self.assertEqual(state["join_url"], "http://10.0.0.5:8765/play")
            phone.send_json({"type": "join", "name": "Ann"})
            self.assertEqual(phone.receive_json()["type"], "joined")
            self.assertEqual(tv.receive_json()["players"][0]["name"], "Ann")
            self.assertEqual(phone.receive_json()["me"], {"name": "Ann"})
            tv.send_json({"type": "advance"})
            self.assertEqual(tv.receive_json()["phase"], "open")
            self.assertEqual(phone.receive_json()["question"]["index"], 0)

    def test_create_app_guest_tv_is_not_host(self) -> None:
        app = create_app(Path(self.dir.name), "http://x")
        with TestClient(app).websocket_connect("/ws/view") as tv:
            self.assertFalse(tv.receive_json()["host"])

    def test_lan_ip_is_an_address(self) -> None:
        self.assertEqual(len(lan_ip().split(".")), 4)
