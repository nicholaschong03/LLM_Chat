from repositories.chat_repository import create_session, get_messages, save_message, get_messages

def test_create_session_and_messages(db_session):
    session = create_session(db_session)
    save_message(db_session, session.id, "user", "Hello")
    msgs = get_messages(db_session, session.id)

    assert len(msgs) == 1
    assert msgs[0].content == "Hello"
