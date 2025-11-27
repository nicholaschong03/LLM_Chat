from pydantic import BaseModel
from datetime import datetime


class SessionResponse(BaseModel):
    session_id: str

class ChatRequest(BaseModel):
    session_id: str
    message: str

class SessionItem(BaseModel):
    id: str
    created_at: datetime

class MessageItem(BaseModel):
    role: str
    content: str
    created_at: datetime