from pydantic import BaseModel


class Fact(BaseModel):
    id: str
    category: str
    fact: str


class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = []


class Citation(BaseModel):
    fact_id: str
    text: str


class ChatResponse(BaseModel):
    response: str
    citations: list[Citation]
