from app.services.document_loader import load_document


def test_load_txt_document(tmp_path):
    file_path = tmp_path / "policy.txt"
    file_path.write_text("员工请假需要提前一天提交申请。", encoding="utf-8")

    text = load_document(str(file_path))

    assert "员工请假" in text