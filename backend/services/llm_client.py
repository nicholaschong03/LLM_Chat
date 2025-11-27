import os
from typing import Iterable, List, Dict
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")
genai.configure(api_key=api_key)

model = genai.GenerativeModel(GEMINI_MODEL)

def stream_chat_completion(messages: List[Dict[str, str]]) -> Iterable[str]:
    """
    messages: list of {"role": "system"|"user"|"assistant", "content": "..."}
    Yields chunks of text from Gemini.
    """
    # Build a simple text prompt from the chat history
    chat_text = ""
    for m in messages:
        role = m["role"]
        chat_text += f"{role}: {m['content']}\n"
    chat_text += "ASSISTANT:"

    # Gemini streaming call
    response = model.generate_content(
        chat_text,
        stream=True
    )
    for chunk in response:
        text = getattr(chunk, "text", None)
        if text:
            yield text