"""`/ws/view`: the TV page. Host commands count only from the host's own machine."""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from quiz_natale.services.game import Game

router = APIRouter()


@router.websocket("/ws/view")
async def view_socket(ws: WebSocket) -> None:
    await ws.accept()
    game: Game = ws.app.state.game
    host = ws.client is not None and ws.client.host in ws.app.state.host_addresses
    await game.add_viewer(ws, host)
    try:
        while True:
            message = await ws.receive_json()
            if isinstance(message, dict):
                await game.host_command(ws, message)
    except WebSocketDisconnect:
        pass
    finally:
        game.remove_viewer(ws)
