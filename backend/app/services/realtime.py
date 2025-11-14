from fastapi import WebSocket

connected_clients = []

async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected_clients.append(websocket)
    try:
        while True:
            data = await websocket.receive_text()
    except Exception:
        connected_clients.remove(websocket)

async def notify_clients(message: str):
    to_remove = []
    for ws in connected_clients:
        try:
            await ws.send_text(message)
        except Exception:
            to_remove.append(ws)
    for ws in to_remove:
        connected_clients.remove(ws)
