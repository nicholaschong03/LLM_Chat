from fastapi import FastAPI, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

from db.base import init_db, get_db
from repositories.chat_repository import create_session, get_messages, save_message, list_sessions, list_messages, list_sessions
from schema.chat import SessionResponse, ChatRequest, SessionItem, MessageItem
from services.chat_logic import build_chat_message
from services.llm_client import stream_chat_completion

app = FastAPI()


@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/api/sessions", response_model=SessionResponse)
def create_chat_session(db: Session = Depends(get_db)):
    session = create_session(db)
    return SessionResponse(session_id=session.id)

@app.post("/api/chat/stream")
def chat_stream(request: ChatRequest, db: Session = Depends(get_db)):
    # 1. Load history from DB
    history = get_messages(db, request.session_id)

    # 2. Build chat messages for LLM client
    messages = build_chat_message(history, request.message)

    # 3. Define generator for streaming response
    def token_generator():
        full_answer = ""

        # Save user message first
        save_message(db, request.session_id, "user", request.message)

        try:
        # Stream from LLM
            for chunk in stream_chat_completion(messages):
                full_answer += chunk
                yield chunk
        except Exception as exc:
            logger.exception("LLM streaming failed")
            yield "\n[Assistant encountered an error. Please try again.]"
            raise HTTPException(status_code=500, detail="LLM streaming failed") from exc
        else:
            # Save assistant message
            save_message(db, request.session_id, "assistant", full_answer)

    return StreamingResponse(token_generator(), media_type="text/plain")



@app.get("/api/sessions", response_model=list[SessionItem])
def get_sessions(db: Session = Depends(get_db)):
    return list_sessions(db)

@app.get("/api/sessions/{session_id}/messages", response_model=list[MessageItem])
def get_messages(session_id: str, db: Session = Depends(get_db)):
    if not get_session(db, session_id):
        raise HTTPException(status_code=404, detail="Session not found")
    return list_messages(db, session_id)