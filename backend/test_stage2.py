from dotenv import load_dotenv

from app.services.rag_service import ask_question


load_dotenv()

question = "员工请假超过3天需要谁审批？"
result = ask_question(question)

print("问题：")
print(result["question"])

print("\n答案：")
print(result["answer"])

print("\n引用来源：")
for source in result["sources"]:
    print(source["source"], "片段：", source["chunk_id"])
    print(source["content"])
    print("-" * 30)