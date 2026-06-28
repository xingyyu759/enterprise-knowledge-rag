from app.services.rag_service import build_prompt


def test_build_prompt_contains_question_and_context():
    question = "员工请假超过3天需要谁审批？"
    context = "请假超过3天需要部门经理审批。"

    prompt = build_prompt(question, context)

    assert question in prompt
    assert context in prompt
    assert "只能根据资料回答" in prompt