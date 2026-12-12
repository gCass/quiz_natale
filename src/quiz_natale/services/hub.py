import asyncio
from contextlib import suppress
from typing import Any

from quiz_natale.services.socket import Socket

REPLACED = 4000  # close code for a player page another page of the same player replaced
STALLED = 4001  # close code for a page that stopped reading (it reconnects by itself)
SEND_TIMEOUT = 2.0  # seconds one send may take before the page counts as stalled


class Hub:
    """Who is connected: TV pages (with their host flag) and player pages by token.

    Sockets are compared by identity: FastAPI's WebSocket is not hashable.
    """

    def __init__(self) -> None:
        self.viewers: list[tuple[Socket, bool]] = []
        self.pages: dict[str, Socket] = {}

    def add_viewer(self, socket: Socket, host: bool) -> None:
        self.viewers.append((socket, host))

    def remove_viewer(self, socket: Socket) -> None:
        self.viewers = [(s, h) for s, h in self.viewers if s is not socket]

    def is_host(self, socket: Socket) -> bool:
        return any(s is socket and host for s, host in self.viewers)

    def bind_page(self, token: str, socket: Socket) -> Socket | None:
        """Link a player page to its player. Returns the page it replaced, if any."""
        old = self.pages.get(token)
        self.pages[token] = socket
        return old if old is not socket else None

    def unbind_page(self, socket: Socket) -> str | None:
        """Forget a page that closed. Returns its token, if it was still the player's page."""
        token = self.token_of(socket)
        if token is not None:
            del self.pages[token]
        return token

    def unbind_token(self, token: str) -> Socket | None:
        """Forget a player's page (the player was removed). Returns the page."""
        return self.pages.pop(token, None)

    def token_of(self, socket: Socket) -> str | None:
        return next((t for t, s in self.pages.items() if s is socket), None)

    def connected(self, token: str) -> bool:
        return token in self.pages

    @staticmethod
    async def send(socket: Socket, message: dict[str, Any]) -> None:
        """Send one message. A socket that already closed is ignored (its handler cleans up);
        one that stops reading is closed after `SEND_TIMEOUT`, so it cannot stall every
        other screen (0004 §1)."""
        try:
            await asyncio.wait_for(socket.send_json(message), SEND_TIMEOUT)
        except TimeoutError:
            await Hub.close(socket, STALLED)
        except Exception:  # noqa: BLE001, S110 - any other send error means the page is gone
            pass

    @staticmethod
    async def close(socket: Socket, code: int) -> None:
        with suppress(Exception):
            await asyncio.wait_for(socket.close(code), SEND_TIMEOUT)
