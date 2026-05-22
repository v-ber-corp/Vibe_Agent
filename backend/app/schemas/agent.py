from pydantic import BaseModel

class CreateAgentRequest(BaseModel):
    name: str
    description: str = ""
    system_prompt: str = ""
    tools: list[str] = []
    guardrails: dict = {}

class AgentResponse(BaseModel):
    id: str
    name: str
    description: str
    system_prompt: str
    tools: list[str]
    guardrails: dict
    created_at: str