from pathlib import Path

from fastapi import APIRouter, File, UploadFile

from app.schemas.document import DocumentRecordResponse, UploadDocumentResponse
from app.services.db_service import list_document_records, save_document_record
from app.services.document_loader import load_document
from app.services.text_splitter import split_text
from app.services.vector_store import add_texts_to_vector_store


router = APIRouter(prefix="/documents", tags=["Documents"])


@router.get("", response_model=list[DocumentRecordResponse])
def list_documents():
    return list_document_records()


@router.post("/upload", response_model=UploadDocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    project_root = Path(__file__).resolve().parents[3]
    raw_dir = project_root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    file_path = raw_dir / file.filename

    content = await file.read()
    file_path.write_bytes(content)

    text = load_document(str(file_path))
    chunks = split_text(text)
    count = add_texts_to_vector_store(chunks, source=file.filename)

    save_document_record(
        filename=file.filename,
        file_type=Path(file.filename).suffix.lower(),
        file_path=str(file_path),
        chunks=count,
    )

    return {
        "filename": file.filename,
        "chunks": count,
        "message": "文档上传并入库成功",
    }