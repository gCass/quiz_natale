"""`/ws/play`: a player's phone."""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from quiz_natale.services.game import Game

router = APIRouter()


@router.websocket("/ws/play")
async def play_socket(ws: WebSocket) -> None:
    await ws.accept()
    game: Game = ws.app.state.game
    try:
        while True:
            message = await ws.receive_json()
            if isinstance(message, dict):
                await game.page_message(ws, message)
    except WebSocketDisconnect:
        pass
    finally:
        await game.page_closed(ws)
