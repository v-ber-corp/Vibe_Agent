from pydantic import BaseModel

class RunRequest(BaseModel):
    input: str

class RunResponse(BaseModel):
    run_id: str
    agent_id: str
    status: str
    ws_url: str