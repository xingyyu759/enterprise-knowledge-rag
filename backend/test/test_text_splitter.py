from app.services.text_splitter import split_text


def test_split_text_returns_chunks():
    text = "员工请假需要提前一天提交申请。" * 50

    chunks = split_text(text)

    assert len(chunks) > 1
    assert all(isinstance(chunk, str) for chunk in chunks)
    assert all(chunk.strip() for chunk in chunks)