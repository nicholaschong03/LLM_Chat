from sqlalchemy.orm import Session
from db.models import ChatSession, ChatMessage
import uuid
from datetime import datetime, timezone

def create_session(db: Session) -> ChatSession:
    """Create a new chat session"""
    session = ChatSession(
        id=str(uuid.uuid4()),
        created_at=datetime.now(timezone.utc)
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

def get_session(db:Session, session_id: str) -> ChatSession | None:
    return db.query(ChatSession).filter(ChatSession.id == session_id).first()
def get_messages(db:Session, session_id: str) -> list[ChatMessage]:
    """Fetch all messages for a session ordered by creation time"""
    return(
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
        .all()
    )

def save_message(db: Session, session_id: str, role: str, content: str) -> ChatMessage:
    """Persist a message (user or assistant) and return it."""
    message = ChatMessage(
        session_id=session_id,
        role=role,
        content=content,
        created_at=datetime.now(timezone.utc)
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def list_sessions(db: Session, limit: int = 20):
    return(
        db.query(ChatSession)
        .order_by(ChatSession.created_at.desc())
        .limit(limit)
        .all()
    )

def list_messages(db: Session, session_id: str):
    return(
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
        .all()
    )