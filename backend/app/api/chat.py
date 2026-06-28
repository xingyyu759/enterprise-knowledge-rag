from fastapi import APIRouter

from app.schemas.chat import ChatHistoryResponse, ChatRequest, ChatResponse
from app.services.db_service import list_chat_messages, save_chat_message
from app.services.rag_service import ask_question


router = APIRouter(prefix="/chat", tags=["Chat"])


@router.get("/history", response_model=list[ChatHistoryResponse])
def list_history():
    return list_chat_messages()


@router.post("/ask", response_model=ChatResponse)
def ask(request: ChatRequest):
    result = ask_question(request.question)

    save_chat_message(
        question=result["question"],
        answer=result["answer"],
        sources=result["sources"],
    )

    return result