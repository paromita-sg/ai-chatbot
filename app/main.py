from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.chatbot import ChatService
from app.config import get_settings

settings = get_settings()
service = ChatService(settings)

app = FastAPI(title=settings.app_name)
app.mount("/static", StaticFiles(directory="static"), name="static")


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
def index() -> FileResponse:
    return FileResponse(Path("static/index.html"))


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    try:
        reply = await service.respond(request.session_id, request.message)
        return ChatResponse(reply=reply)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Chat request failed: {exc}") from exc


@app.delete("/api/chat/{session_id}")
def reset_session(session_id: str) -> dict[str, str]:
    service.reset(session_id)
    return {"status": "ok", "session_id": session_id}
