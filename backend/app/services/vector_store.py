import os

from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.services.embedding_service import get_embeddings


def get_vector_store() -> Chroma:##创建并返回chrome对象，向量数据库
    chroma_dir = os.getenv("CHROMA_DIR", "./enterprise_knowledge-rag/data/chroma")

    return Chroma(
        collection_name="enterprise_docs",
        embedding_function=get_embeddings(),##文本转向量时调用emb
        persist_directory=chroma_dir,##存进chroma
    )


def add_texts_to_vector_store(chunks: list[str], source: str) -> int:##负责把切好的文本段落存入向量数据库
    documents = []

    for index, chunk in enumerate(chunks):
        documents.append(
            Document(
                page_content=chunk,
                metadata={
                    "source": source,
                    "chunk_id": index,
                },
            )
        )

    vector_store = get_vector_store()
    vector_store.add_documents(documents)

    return len(documents)


def search_similar_texts(question: str, k: int = 3):##根据用户问题，从chroma中找最相关的片段
    vector_store = get_vector_store()
    return vector_store.similarity_search(question, k=k)