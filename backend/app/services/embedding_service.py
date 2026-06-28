import os

from langchain_core.embeddings import Embeddings
from openai import OpenAI
class DashScopeEmbeddings(Embeddings):
    def __init__(self):
        api_key = os.getenv("DASHSCOPE_API_KEY")

        if not api_key:
            raise ValueError("请先在 .env 中配置 DASHSCOPE_API_KEY")

        self.model = os.getenv("DASHSCOPE_EMBEDDING_MODEL", "text-embedding-v4")
        self.base_url = os.getenv(
            "DASHSCOPE_BASE_URL",
            "https://dashscope.aliyuncs.com/compatible-mode/v1",
        )
        self.dimensions = int(os.getenv("DASHSCOPE_EMBEDDING_DIMENSIONS", "1024"))

        self.client = OpenAI(
            api_key=api_key,
            base_url=self.base_url,
        )

    def embed_documents(self, texts: list[str]) -> list[list[float]]:##文档入库
        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
            dimensions=self.dimensions,
            encoding_format="float",
        )

        return [item.embedding for item in response.data]

    def embed_query(self, text: str) -> list[float]:##用户提问检索：将用户的的提问转化为向量
        return self.embed_documents([text])[0]
    

def get_embeddings() -> Embeddings:
    return DashScopeEmbeddings()
##把千问的embedding模型封装成LangChain和chrome的Embeddings类，方便后续使用