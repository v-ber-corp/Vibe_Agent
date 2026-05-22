from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.schemas.run import RunRequest, RunResponse
from app.routers.agents import _agents
from app.agent.runner import run_agent, set_approval, cancel_run
from datetime import datetime, timezone
from pydantic import BaseModel
import uuid

router = APIRouter(tags=["runs"])

_runs: dict[str, dict] = {}

class ApproveRequest(BaseModel):
    step_id: str
    approved: bool

@router.post("/agents/{agent_id}/runs", status_code=202)
async def start_run(
    agent_id: str,
    body: RunRequest,
    background_tasks: BackgroundTasks
):
    agent = _agents.get(agent_id)
    if not agent:
        raise HTTPException(404, detail="Agent not found")

    run_id = f"run_{uuid.uuid4().hex[:8]}"
    run = {
        "run_id": run_id,
        "agent_id": agent_id,
        "status": "pending",
        "input": body.input,
        "started_at": datetime.now(timezone.utc).isoformat()
    }
    _runs[run_id] = run

    # Запускаємо runner у фоні — він стрімить events у WS
    background_tasks.add_task(run_agent, run_id, agent, body.input)

    return {
        "run_id": run_id,
        "agent_id": agent_id,
        "status": "pending",
        "ws_url": f"ws://localhost:8000/ws/runs/{run_id}"
    }

@router.get("/runs/{run_id}")
async def get_run(run_id: str):
    run = _runs.get(run_id)
    if not run:
        raise HTTPException(404, detail="Run not found")
    return run

@router.post("/runs/{run_id}/approve")
async def approve(run_id: str, body: ApproveRequest):
    await set_approval(run_id, body.step_id, body.approved)
    return {"ok": True}

@router.post("/runs/{run_id}/cancel")
async def cancel(run_id: str):
    await cancel_run(run_id)
    return {"ok": True}