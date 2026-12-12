import unittest
from unittest import mock

from fake_socket import FakeSocket

from quiz_natale.services.hub import STALLED, Hub


class TestHub(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.hub = Hub()
        self.a = FakeSocket()
        self.b = FakeSocket()

    def test_add_viewer_and_is_host(self) -> None:
        self.hub.add_viewer(self.a, True)
        self.hub.add_viewer(self.b, False)
        self.assertTrue(self.hub.is_host(self.a))
        self.assertFalse(self.hub.is_host(self.b))
        self.assertFalse(self.hub.is_host(FakeSocket()))

    def test_remove_viewer(self) -> None:
        self.hub.add_viewer(self.a, True)
        self.hub.remove_viewer(self.a)
        self.assertEqual(self.hub.viewers, [])

    def test_bind_page_returns_the_replaced_page(self) -> None:
        self.assertIsNone(self.hub.bind_page("t", self.a))
        self.assertIs(self.hub.bind_page("t", self.b), self.a)
        self.assertIsNone(self.hub.bind_page("t", self.b))

    def test_unbind_page_only_the_current_one(self) -> None:
        self.hub.bind_page("t", self.a)
        self.hub.bind_page("t", self.b)
        self.assertIsNone(self.hub.unbind_page(self.a))
        self.assertTrue(self.hub.connected("t"))
        self.assertEqual(self.hub.unbind_page(self.b), "t")
        self.assertFalse(self.hub.connected("t"))

    def test_unbind_token(self) -> None:
        self.hub.bind_page("t", self.a)
        self.assertIs(self.hub.unbind_token("t"), self.a)
        self.assertIsNone(self.hub.unbind_token("t"))

    def test_token_of(self) -> None:
        self.hub.bind_page("t", self.a)
        self.assertEqual(self.hub.token_of(self.a), "t")
        self.assertIsNone(self.hub.token_of(self.b))

    def test_connected(self) -> None:
        self.assertFalse(self.hub.connected("t"))
        self.hub.bind_page("t", self.a)
        self.assertTrue(self.hub.connected("t"))

    async def test_send_ignores_a_closed_socket(self) -> None:
        await Hub.send(self.a, {"type": "x"})
        await Hub.send(FakeSocket(broken=True), {"type": "x"})
        self.assertEqual(self.a.sent, [{"type": "x"}])

    async def test_send_closes_a_stalled_socket(self) -> None:
        stalled = FakeSocket(stalled=True)
        with mock.patch("quiz_natale.services.hub.SEND_TIMEOUT", 0.01):
            await Hub.send(stalled, {"type": "x"})
        self.assertEqual(stalled.closed, STALLED)
        self.assertEqual(stalled.sent, [])

    async def test_close_ignores_a_closed_socket(self) -> None:
        await Hub.close(self.a, 4000)
        await Hub.close(FakeSocket(broken=True), 4000)
        self.assertEqual(self.a.closed, 4000)
