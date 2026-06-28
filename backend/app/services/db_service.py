import json

from app.db.database import SessionLocal
from app.db.models import ChatMessage, DocumentRecord


def save_document_record(
    filename: str,
    file_type: str,
    file_path: str,
    chunks: int,
) -> DocumentRecord:
    with SessionLocal() as db:
        record = DocumentRecord(
            filename=filename,
            file_type=file_type,
            file_path=file_path,
            chunks=chunks,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return record


def save_chat_message(question: str, answer: str, sources: list[dict]) -> ChatMessage:
    with SessionLocal() as db:
        record = ChatMessage(
            question=question,
            answer=answer,
            sources=json.dumps(sources, ensure_ascii=False),
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return record


def list_document_records(limit: int = 20) -> list[DocumentRecord]:
    with SessionLocal() as db:
        return (
            db.query(DocumentRecord)
            .order_by(DocumentRecord.created_at.desc())
            .limit(limit)
            .all()
        )


def list_chat_messages(limit: int = 20) -> list[ChatMessage]:
    with SessionLocal() as db:
        return (
            db.query(ChatMessage)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
            .all()
        )