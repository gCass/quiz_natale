from typing import Any, Protocol


class Socket(Protocol):
    """What the services need from a WebSocket (FastAPI's, or a fake in tests)."""

    async def send_json(self, data: Any, mode: str = "text") -> None: ...

    async def close(self, code: int = 1000, reason: str | None = None) -> None: ...
