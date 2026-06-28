import os
import requests
import streamlit as st


API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")


st.set_page_config(
    page_title="企业智能知识库问答系统",
    page_icon="📚",
    layout="wide",
)

st.title("企业智能知识库问答系统")

with st.sidebar:
    st.header("文档上传")

    uploaded_file = st.file_uploader(
        "上传 PDF、Word 或 TXT 文档",
        type=["pdf", "doc", "docx", "txt"],
    )

    if uploaded_file is not None:
        if st.button("上传并入库", type="primary"):
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type or "application/octet-stream",
                )
            }

            with st.spinner("正在上传并写入知识库..."):
                response = requests.post(
                    f"{API_BASE_URL}/documents/upload",
                    files=files,
                    timeout=120,
                )

            if response.status_code == 200:
                result = response.json()
                st.success(
                    f"上传成功：{result['filename']}，切分片段数：{result['chunks']}"
                )
            else:
                st.error("上传失败")
                st.code(response.text)

    st.divider()
    st.header("文档记录")

    try:
        doc_response = requests.get(f"{API_BASE_URL}/documents", timeout=10)
        if doc_response.status_code == 200:
            documents = doc_response.json()
            if documents:
                for doc in documents[:10]:
                    st.caption(
                        f"{doc['filename']} | {doc['chunks']} 段 | {doc['created_at'][:19]}"
                    )
            else:
                st.caption("暂无文档记录")
        else:
            st.caption("文档记录加载失败")
    except requests.RequestException:
        st.caption("后端未连接，无法加载文档记录")

    st.divider()
    st.header("最近问答")

    try:
        history_response = requests.get(f"{API_BASE_URL}/chat/history", timeout=10)
        if history_response.status_code == 200:
            history = history_response.json()
            if history:
                for item in history[:5]:
                    with st.expander(item["question"][:30]):
                        st.write(item["answer"])
                        st.caption(item["created_at"][:19])
            else:
                st.caption("暂无问答记录")
        else:
            st.caption("问答记录加载失败")
    except requests.RequestException:
        st.caption("后端未连接，无法加载问答记录")

st.subheader("知识库问答")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("请输入你的问题，例如：员工请假超过3天需要谁审批？")

if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("正在检索知识库并生成答案..."):
            response = requests.post(
                f"{API_BASE_URL}/chat/ask",
                json={"question": question},
                timeout=120,
            )

        if response.status_code == 200:
            result = response.json()
            answer = result["answer"]

            st.markdown(answer)

            sources = result.get("sources", [])
            if sources:
                with st.expander("查看引用来源"):
                    for index, source in enumerate(sources, start=1):
                        st.markdown(
                            f"**来源 {index}：** {source['source']}，片段：{source['chunk_id']}"
                        )
                        st.write(source["content"])
                        st.divider()

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                }
            )
        else:
            error_message = "问答请求失败"
            st.error(error_message)
            st.code(response.text)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_message,
                }
            )