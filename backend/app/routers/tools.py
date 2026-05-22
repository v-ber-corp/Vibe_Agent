from fastapi import APIRouter

router = APIRouter(tags=["tools"])

@router.get("/tools")
async def list_tools():
    return {"tools": [
        {
            "name": "web_search",
            "display_name": "Web Search",
            "description": "Search the internet for current information"
        },
        {
            "name": "code_executor",
            "display_name": "Code Executor",
            "description": "Execute Python code in a sandboxed environment"
        },
        {
            "name": "database_tool",
            "display_name": "Database Tool",
            "description": "Execute SQL queries on the PostgreSQL database"
        },
    ]}