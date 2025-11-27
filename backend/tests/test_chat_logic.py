from services.chat_logic import build_chat_message
from db.models import ChatMessage
from repositories.chat_repository import (
    create_session,
    get_session,
    save_message,
    get_messages,
    list_sessions,
    list_messages,
)

def make_msg(role, content):
    return ChatMessage(session_id="s", role=role, content=content)

def test_build_chat_message():
    history = [make_msg("user", "Hi"), make_msg("assistant", "Hello, how can I help you?")]
    messages = build_chat_message(history, "How are you?")
    assert messages[0] == {"role": "system", "content": "You are a helpful AI assistant."}
    assert messages[1] == {"role": "user", "content": "Hi"}
    assert messages[2]["role"] == "assistant"
    assert messages[-1] == {"role": "user", "content": "How are you?"}

def test_list_sessions(db_session):
    session1 = create_session(db_session)
    session2 = create_session(db_session)
    sessions = list_sessions(db_session)
    assert len(sessions) == 2
    assert sessions[0].id == session2.id
    assert sessions[1].id == session1.id

def test_list_messages(db_session):
    session = create_session(db_session)
    save_message(db_session, session.id, "user", "Hello")
    save_message(db_session, session.id, "assistant", "Hello, how can I help you?")
    messages = list_messages(db_session, session.id)
    assert len(messages) == 2
    assert messages[0].content == "Hello"
    assert messages[1].content == "Hello, how can I help you?"

def test_get_session(db_session):
    session = create_session(db_session)
    saved_session = get_session(db_session, session.id)
    assert saved_session is not None
    assert saved_session.id == session.id
    assert saved_session.created_at == session.created_at