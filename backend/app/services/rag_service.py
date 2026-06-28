from app.services.llm_service import generate_answer
from app.services.vector_store import search_similar_texts


def build_context(docs) -> str:
    context_parts = []

    for index, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "未知来源")
        chunk_id = doc.metadata.get("chunk_id", "未知片段")

        context_parts.append(
            f"[资料{index}]\n"
            f"来源：{source}\n"
            f"片段编号：{chunk_id}\n"
            f"内容：{doc.page_content}"
        )

    return "\n\n".join(context_parts)


def build_prompt(question: str, context: str) -> str:
    return f"""
请根据下面的企业知识库资料回答问题。

要求：
1. 只能根据资料回答。
2. 如果资料中没有答案，请回答“根据当前知识库资料，无法确定答案”。
3. 回答要简洁、准确。
4. 回答最后列出引用来源。

企业知识库资料：
{context}

用户问题：
{question}
""".strip()


def ask_question(question: str) -> dict:##根据用户问题，从chroma中找最相关的片段，构建prompt传给千问的chat模型，返回回答内容和引用来源。
    docs = search_similar_texts(question, k=3)
    context = build_context(docs)
    prompt = build_prompt(question, context)
    answer = generate_answer(prompt)

    sources = []

    for doc in docs:
        sources.append(
            {
                "source": doc.metadata.get("source", "未知来源"),
                "chunk_id": doc.metadata.get("chunk_id", "未知片段"),
                "content": doc.page_content,
            }
        )

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
    }##把检索和问答的结果封装成一个字典，返回给前端