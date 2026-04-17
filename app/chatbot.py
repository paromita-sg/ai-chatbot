from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

from app.config import Settings
from app.prompts import SYSTEM_PROMPT


@dataclass
class Message:
    role: str
    content: str


class SessionStore:
    """Tiny in-memory store for demo purposes."""

    def __init__(self, max_history: int) -> None:
        self.max_history = max_history
        self._sessions: dict[str, list[Message]] = {}

    def append(self, session_id: str, message: Message) -> None:
        history = self._sessions.setdefault(session_id, [])
        history.append(message)
        self._sessions[session_id] = history[-self.max_history :]

    def get(self, session_id: str) -> list[Message]:
        return self._sessions.get(session_id, [])

    def reset(self, session_id: str) -> None:
        self._sessions.pop(session_id, None)


class OllamaClient:
    def __init__(self, settings: Settings) -> None:
        self.base_url = settings.ollama_base_url.rstrip("/")
        self.model = settings.ollama_model
        self.timeout = settings.request_timeout_seconds

    async def chat(self, messages: list[Message]) -> str:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "stream": False,
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(f"{self.base_url}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()

        return data["message"]["content"]


class ChatService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.store = SessionStore(max_history=settings.max_history_messages)
        self.provider = OllamaClient(settings)

    async def respond(self, session_id: str, user_message: str) -> str:
        self.store.append(session_id, Message(role="user", content=user_message))

        history = [Message(role="system", content=SYSTEM_PROMPT), *self.store.get(session_id)]
        assistant_reply = await self.provider.chat(history)

        self.store.append(session_id, Message(role="assistant", content=assistant_reply))
        return assistant_reply

    def reset(self, session_id: str) -> None:
        self.store.reset(session_id)
