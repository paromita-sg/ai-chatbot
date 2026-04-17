# PARO: Beginner-Friendly Open-Source AI Chatbot

PARO is a simple chatbot starter kit designed to help a strong full-stack developer who is new to AI/ML learn by building.

It uses:
- **FastAPI** for backend APIs
- **Ollama** for running open-source LLMs locally
- A tiny **vanilla JS UI** for chat
- In-memory session memory to keep context

---

## 1) What you are building

You are building a local AI assistant with this flow:

1. Browser sends your message to `/api/chat`.
2. FastAPI receives it and stores conversation history by `session_id`.
3. FastAPI calls Ollama's `/api/chat` endpoint with a system prompt + history.
4. Model response comes back to UI.

This teaches the most important chatbot architecture pieces without extra complexity.

---

## 2) Prerequisites

- Python 3.11+
- [Ollama](https://ollama.com/) installed and running

Then pull a model (example):

```bash
ollama pull llama3.1:8b
```

---

## 3) Run the app

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open: `http://localhost:8000`

---

## 4) How to customize PARO

### Change the model
Edit `.env`:

```env
OLLAMA_MODEL=llama3.1:8b
```

Try others (examples):
- `mistral:7b`
- `qwen2.5:7b`

### Change behavior
Edit the system prompt in `app/prompts.py`.

### Add persistent memory
Swap `SessionStore` (in-memory) with Redis/Postgres.

---

## 5) Learning path (quick)

1. **Prompting basics**: tune `SYSTEM_PROMPT`.
2. **Model ops**: compare latency/quality across models.
3. **Memory**: persist sessions.
4. **RAG**: add your docs using embeddings + vector DB.
5. **Safety**: add moderation, prompt-injection defenses.
6. **Evaluation**: measure helpfulness and factuality.

---

## 6) API quick reference

### POST `/api/chat`
Request:

```json
{
  "session_id": "abc-123",
  "message": "What is an embedding?"
}
```

Response:

```json
{
  "reply": "..."
}
```

### DELETE `/api/chat/{session_id}`
Clears the in-memory history for that session.

---

## 7) Production notes

This starter is intentionally simple. For production:

- Add auth and rate limits
- Add durable storage (Postgres/Redis)
- Add observability (logs, traces, metrics)
- Use streaming responses (SSE/WebSocket)
- Add automated eval tests for model behavior

---

If you want, next step I can generate **PARO v2** with:
- streaming tokens,
- document Q&A (RAG),
- and conversation persistence.
