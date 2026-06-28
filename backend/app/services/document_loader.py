from pathlib import Path

import docx2txt
from pypdf import PdfReader


def load_document(file_path: str) -> str:
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".txt":
        return path.read_text(encoding="utf-8")

    if suffix == ".pdf":
        reader = PdfReader(file_path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    if suffix in [".doc", ".docx"]:
        return docx2txt.process(file_path)##读取不同类型的文档，返回文本内容

    raise ValueError(f"Unsupported file type: {suffix}")