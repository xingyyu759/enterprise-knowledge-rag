from dotenv import load_dotenv
from fastapi import FastAPI

from app.api import chat, documents


load_dotenv()

app = FastAPI(
    title="Enterprise Knowledge Base QA System",
    description="企业智能知识库问答系统",
    version="0.1.0",
)

app.include_router(chat.router)
app.include_router(documents.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/health")
def health_check():
    return {"status": "ok"}