from pydantic import BaseModel
from typing import List, Dict, Any

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    bot_name: str
    response: str
    sources: List[str]
    details: Dict[str, Any]