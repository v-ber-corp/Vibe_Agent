import asyncio
from collections import defaultdict
from typing import AsyncIterator

_agents: dict[str, dict] = {}
_runs: dict[str, dict] = {}
_run_queues: dict[str, asyncio.Queue] = defaultdict(asyncio.Queue)
_approval_results: dict[str, dict] = {}
_approval_events: dict[str, asyncio.Event] = {}
_cancel_flags: dict[str, bool] = {}

async def run_agent(run_id: str, agent: dict, input_text: str):
    """
    Поки — заглушка що стрімить тестові events.
    Потім замінити це на LangGraph.
    Головне: в кінці обов'язково queue.put(None)
    """
    queue = _run_queues[run_id]

    await asyncio.sleep(0.3)
    await queue.put({
        "type": "step",
        "step": {
            "id": "step_001",
            "sequence": 1,
            "type": "thought",
            "content": f"Отримав запит: {input_text}. Починаю аналіз.",
            "timestamp": "2026-05-22T12:00:00Z"
        },
        "timestamp": "2026-05-22T12:00:00Z"
    })

    await asyncio.sleep(0.5)
    await queue.put({
        "type": "step",
        "step": {
            "id": "step_002",
            "sequence": 2,
            "type": "tool_call",
            "tool_name": "web_search",
            "tool_input": {"query": input_text},
            "timestamp": "2026-05-22T12:00:01Z"
        },
        "timestamp": "2026-05-22T12:00:01Z"
    })

    await asyncio.sleep(0.5)
    await queue.put({
        "type": "step",
        "step": {
            "id": "step_003",
            "sequence": 3,
            "type": "final_answer",
            "content": "Це тестова відповідь агента. Жора замінить на реальну.",
            "timestamp": "2026-05-22T12:00:02Z"
        },
        "timestamp": "2026-05-22T12:00:02Z"
    })

    await asyncio.sleep(0.2)
    await queue.put({
        "type": "done",
        "run_id": run_id,
        "status": "completed",
        "output": "Тестова відповідь агента.",
        "step_count": 3,
        "tools_used": ["web_search"],
        "total_duration_ms": 1500,
        "timestamp": "2026-05-22T12:00:03Z"
    })

    await queue.put(None)

async def subscribe_to_run(run_id: str) -> AsyncIterator[dict]:
    queue = _run_queues[run_id]
    while True:
        event = await queue.get()
        if event is None:
            break
        yield event

async def set_approval(run_id: str, step_id: str, approved: bool):
    _approval_results[run_id] = {"step_id": step_id, "approved": approved}
    if run_id in _approval_events:
        _approval_events[run_id].set()

async def cancel_run(run_id: str):
    _cancel_flags[run_id] = True