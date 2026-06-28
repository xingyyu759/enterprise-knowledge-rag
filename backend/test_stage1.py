from pathlib import Path

from dotenv import load_dotenv

from app.services.document_loader import load_document
from app.services.text_splitter import split_text
from app.services.vector_store import add_texts_to_vector_store, search_similar_texts


load_dotenv()

project_root = Path(__file__).resolve().parents[1]
file_path = project_root / "data" / "raw" / "employee_policy.txt"

text = load_document(str(file_path))
print("文档内容：")
print(text)

chunks = split_text(text)
print("\n切分后的片段数量：", len(chunks))

count = add_texts_to_vector_store(chunks, source="employee_policy.txt")
print("\n写入 Chroma 的片段数量：", count)

question = "员工请假超过3天需要谁审批？"
results = search_similar_texts(question)

print("\n问题：", question)
print("\n检索结果：")

for doc in results:
    print("来源：", doc.metadata)
    print("内容：", doc.page_content)
    print("-" * 30)