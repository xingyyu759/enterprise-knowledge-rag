from datetime import datetime

from pydantic import BaseModel


class UploadDocumentResponse(BaseModel):
    filename: str
    chunks: int
    message: str


class DocumentRecordResponse(BaseModel):
    id: int
    filename: str
    file_type: str
    file_path: str
    chunks: int
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }