from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    user_id: str
    message: str
    history: Optional[List[Message]] = []

class ChatResponse(BaseModel):
    response: str
    is_crisis: bool
