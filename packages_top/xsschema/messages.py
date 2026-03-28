from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class Message(BaseModel):
    role: str
    content: str
    
class GenerateRequest(BaseModel):
    model: str
    messages: List[Message]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = None
    stream: Optional[bool] = False
    options: Optional[Dict[str, Any]] = None

class GenerateResponse(BaseModel):
    text: str
    model: str
    usage: Optional[Dict[str, int]] = None
    finish_reason: Optional[str] = None

class EmbedRequest(BaseModel):
    model: str
    input: str # Chấp nhận input dạng string hoặc tương lai có thể là mảng string
    options: Optional[Dict[str, Any]] = None

class EmbedResponse(BaseModel):
    embedding: List[float] # Mảng các số thực vector
    model: str
    usage: Optional[Dict[str, int]] = None
