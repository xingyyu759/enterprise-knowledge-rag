from datetime import datetime

from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


class SourceItem(BaseModel):
    source: str
    chunk_id: int | str
    content: str


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceItem]


class ChatHistoryResponse(BaseModel):
    id: int
    question: str
    answer: str
    sources: str
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }