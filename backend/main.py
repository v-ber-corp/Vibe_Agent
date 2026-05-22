from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import agents, runs, websocket, tools

app = FastAPI(title="Agentic Studio API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agents.router, prefix="/api/v1")
app.include_router(runs.router,   prefix="/api/v1")
app.include_router(tools.router,  prefix="/api/v1")
app.include_router(websocket.router)  # без prefix

@app.get("/health")
async def health():
    return {"status": "ok", "version": "1.0.0"}