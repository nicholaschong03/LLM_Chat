from typing import List, Dict
from db.models import ChatMessage

SYSTEM_PROMPT = "You are a helpful AI assistant."

def build_chat_message(history: List[ChatMessage], new_user_message: str) -> List[Dict[str, str]]:
    """
     Convert DB chat history + new user message into a list of
    {"role": ..., "content": ...} dicts suitable for the LLM client.
    """
    messages: List[Dict[str, str]] = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    for msg in history:
        messages.append({"role": msg.role, "content": msg.content})
    messages.append({"role": "user", "content": new_user_message})
    return messages