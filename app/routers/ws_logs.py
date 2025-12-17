from fastapi import APIRouter, WebSocket
from app.core.logger import log

router = APIRouter()

@router.websocket("/ws/logs")
async def websocket_logs(ws: WebSocket):
    await ws.accept()
    await ws.send_text("🔴 Live logs connected")
    while True:
        await ws.send_text("Sample log line")
