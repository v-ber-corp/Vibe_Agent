from fastapi import APIRouter, HTTPException
from app.schemas.agent import CreateAgentRequest, AgentResponse
from datetime import datetime, timezone
import uuid

router = APIRouter(prefix="/agents", tags=["agents"])

# In-memory замість БД
_agents: dict[str, dict] = {}

@router.post("", status_code=201)
async def create_agent(body: CreateAgentRequest):
    agent_id = f"agt_{uuid.uuid4().hex[:8]}"
    agent = {
        "id": agent_id,
        "name": body.name,
        "description": body.description,
        "system_prompt": body.system_prompt,
        "tools": body.tools,
        "guardrails": body.guardrails,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    _agents[agent_id] = agent
    return agent

@router.get("")
async def list_agents():
    items = list(_agents.values())
    return {"items": items, "total": len(items)}

@router.get("/{agent_id}")
async def get_agent(agent_id: str):
    agent = _agents.get(agent_id)
    if not agent:
        raise HTTPException(404, detail="Agent not found")
    return agent

@router.put("/{agent_id}")
async def update_agent(agent_id: str, body: CreateAgentRequest):
    if agent_id not in _agents:
        raise HTTPException(404, detail="Agent not found")
    _agents[agent_id].update(body.model_dump())
    return _agents[agent_id]

@router.delete("/{agent_id}", status_code=204)
async def delete_agent(agent_id: str):
    if agent_id not in _agents:
        raise HTTPException(404, detail="Agent not found")
    del _agents[agent_id]