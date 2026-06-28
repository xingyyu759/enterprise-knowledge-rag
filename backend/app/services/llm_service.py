import os

from openai import OpenAI


def get_llm_client() -> OpenAI:
    api_key = os.getenv("DASHSCOPE_API_KEY")

    if not api_key:
        raise ValueError("请先在 .env 中配置 DASHSCOPE_API_KEY")

    base_url = os.getenv(
        "DASHSCOPE_BASE_URL",
        "https://dashscope.aliyuncs.com/compatible-mode/v1",
    )

    return OpenAI(
        api_key=api_key,
        base_url=base_url,
    )


def generate_answer(prompt: str) -> str:##把prompt传给千问的chat模型，返回回答内容。
    model = os.getenv("DASHSCOPE_CHAT_MODEL", "qwen3.6-plus")
    client = get_llm_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "你是企业知识库问答助手。请只根据用户提供的资料回答问题，不要编造资料中没有的信息。",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content
##把prompt传给千问的chat模型，返回回答内容。