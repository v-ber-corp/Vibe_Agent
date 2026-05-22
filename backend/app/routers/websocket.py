from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.agent.runner import subscribe_to_run

router = APIRouter(tags=["websocket"])

@router.websocket("/ws/runs/{run_id}")
async def websocket_run(websocket: WebSocket, run_id: str):
    await websocket.accept()
    try:
        async for event in subscribe_to_run(run_id):
            await websocket.send_json(event)
    except WebSocketDisconnect:
        pass