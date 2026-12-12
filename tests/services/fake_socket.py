import asyncio
from typing import Any


class FakeSocket:
    """A WebSocket that records what the server sends."""

    def __init__(self, broken: bool = False, stalled: bool = False) -> None:
        self.sent: list[dict[str, Any]] = []
        self.closed: int | None = None
        self.broken = broken
        self.stalled = stalled  # sends never finish, like a phone that stopped reading

    async def send_json(self, data: Any, mode: str = "text") -> None:
        if self.broken:
            raise RuntimeError("socket closed")
        if self.stalled:
            await asyncio.Event().wait()
        self.sent.append(data)

    async def close(self, code: int = 1000, reason: str | None = None) -> None:
        if self.broken:
            raise RuntimeError("socket closed")
        self.closed = code

    def last(self, kind: str) -> dict[str, Any]:
        """The last message of this type."""
        return next(m for m in reversed(self.sent) if m["type"] == kind)
