# 企业智能知识库问答系统

基于 FastAPI、Streamlit、LangChain、Chroma、MySQL 和通义千问 API 实现的企业文档知识库问答系统。

系统支持上传企业制度、产品说明、课程资料、技术文档等文件，自动完成文档解析、文本切分、向量化入库，并基于 RAG 技术进行知识库问答，返回答案和引用来源。

## 功能特性

- 支持上传 PDF、Word、TXT 文档
- 支持文档解析与文本切分
- 使用通义千问 `text-embedding-v4` 生成 Embedding
- 使用 Chroma 进行向量存储与语义检索
- 使用通义千问 `qwen3.6-plus` 生成 RAG 答案
- 支持答案引用来源展示
- 提供 FastAPI 后端接口
- 提供 Streamlit 前端界面
- 使用 MySQL 保存文档记录和问答历史
- 支持 Docker Compose 一键部署

## 技术栈

- Python
- FastAPI
- Streamlit
- LangChain
- Chroma
- MySQL
- SQLAlchemy
- 通义千问 API
- Docker / Docker Compose
- pytest

## 项目结构

```text
enterprise_knowledge-rag
├── backend
│   ├── app
│   │   ├── api
│   │   ├── db
│   │   ├── schemas
│   │   └── services
│   ├── test_stage1.py
│   └── test_stage2.py
├── frontend
│   └── streamlit_app.py
├── data
│   ├── raw
│   └── chroma
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
├── requirements.txt
└── README.md