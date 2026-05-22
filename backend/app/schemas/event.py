from pydantic import BaseModel
from typing import Any, Optional

class StepEvent(BaseModel):
    id: str
    sequence: int
    type: str          # thought, tool_call, tool_result, final_answer
    content: Optional[str] = None
    tool_name: Optional[str] = None
    tool_input: Optional[dict] = None
    tool_output: Optional[Any] = None
    timestamp: str

class WSMessage(BaseModel):
    type: str          # connected, step, done, error
    run_id: Optional[str] = None
    step: Optional[StepEvent] = None
    status: Optional[str] = None
    output: Optional[str] = None
    timestamp: str