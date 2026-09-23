"""Khắc phục điểm yếu: is_sensitive_note quét NỘI DUNG (#10) + _judge_answerable parse-fail (#7)."""
from __future__ import annotations

from pathlib import Path

import secondbrain.wiki as wiki
from secondbrain.vault_io import Note


def _note(body: str, meta: dict | None = None, path: str = "vault/_Wiki/x.md") -> Note:
    return Note(Path(path), meta or {}, body)


def test_sensitive_detects_secret_in_body():
    """Note QUÊN gắn nhãn nhưng body chứa khoá thật → vẫn bị loại khỏi cloud."""
    assert wiki.is_sensitive_note(_note("khoá: sk-q8Xm2LwT9vRk4ZpN7cYb1HdF3sJ6"))
    assert wiki.is_sensitive_note(_note("token: ghp_" + "a" * 36))
    assert wiki.is_sensitive_note(_note("-----BEGIN RSA PRIVATE KEY-----\nMIIE...\n-----END"))
    assert wiki.is_sensitive_note(_note("password = hunter2Qz81mxT"))
    assert wiki.is_sensitive_note(_note("cấu hình api_key: AIza" + "B" * 35))
    assert wiki.is_sensitive_note(_note("secret: 'Zk3pQw9xLm2vRt7y'"))
    assert wiki.is_sensitive_note(_note("password: correcthorsebatterystaple"))  # dài, chữ thường


def test_sensitive_ignores_doc_placeholders():
    """README repo chép vào tin radar: giá trị MẪU không phải secret → KHÔNG loại khỏi truy hồi."""
    for body in (
        'client = Client(api_key="your-api-key")',
        'api_key="fc-YOUR_API_KEY"',
        "apiKey: 'YOUR_PUBLIC_API_KEY', secret: 'YOUR_SECRET_PRIVATE_KEY'",
        'token="dapi-xxxxxxxx"',
        'password: "replace-with-a-strong-password"',
        'secret: "change-this-to-a-secure-random-string"',
        'api_key="ROBOFLOW_API_KEY"',                        # tên biến env
        "PASSWORD=admin_password",                           # chỉ nhắc lại tên key
        'apiKey: "openai-oauth"',                            # chữ thường ngắn = tên
        "ví dụ ghp_aBcDeFgHiJkLmNoPqRsTuVwXyZ0123456789 và AKIA1234567890123456",  # token bịa dãy
        "AWS docs: AKIAIOSFODNN7EXAMPLE",
    ):
        assert not wiki.is_sensitive_note(_note(body)), body


def test_sensitive_path_checks_folders_not_titles():
    """Tên FILE là tiêu đề tin ('Even the Secret Service…') → không coi là nhãn nhạy cảm."""
    news = "radar-vault/00_Inbox/Even_the_Secret_Service.md"
    assert not wiki.is_sensitive_note(_note("tin", path=news))
    assert wiki.is_sensitive_note(_note("x", path="vault/_Sensitive/note.md"))


def test_sensitive_ignores_prose_mentions():
    """Chỉ NHẮC khái niệm (không có giá trị secret) → KHÔNG oan (precision-first)."""
    assert not wiki.is_sensitive_note(_note("Bài giải thích API key là gì, cách xoay token."))
    assert not wiki.is_sensitive_note(_note("Đặt password mạnh; đừng commit secret lên git."))


def test_sensitive_still_honors_path_and_meta():
    assert wiki.is_sensitive_note(_note("nội dung thường", path="vault/secret/a.md"))
    assert wiki.is_sensitive_note(_note("x", meta={"tags": ["confidential"]}))


def test_sensitive_detects_credit_card_luhn():
    """PII số thẻ (#10 vá): tiền tố thẻ thật + Luhn → loại khỏi cloud, kể cả nhóm cách/gạch."""
    assert wiki.is_sensitive_note(_note("thẻ Visa 4111111111111111 hết hạn 12/28"))
    assert wiki.is_sensitive_note(_note("số: 4111 1111 1111 1111"))          # nhóm bằng cách
    assert wiki.is_sensitive_note(_note("5555-5555-5555-4444"))              # Mastercard, gạch
    assert wiki.is_sensitive_note(_note("Amex 378282246310005"))            # 15 số, prefix 37


def test_card_detection_precision_first():
    """KHÔNG oan: Luhn-fail, sai tiền tố, hay số dài không phải thẻ (năm/ID/hash) → bỏ qua."""
    assert not wiki.is_sensitive_note(_note("4111 1111 1111 1112"))          # prefix đúng, Luhn SAI
    assert not wiki.is_sensitive_note(_note("mã đơn 1234567890123456"))      # sai tiền tố thẻ
    assert not wiki.is_sensitive_note(_note("phiên bản 2026.07.22 build 100"))  # số ngắn/năm
    assert not wiki.is_sensitive_note(_note("commit a1b2c3d4e5f6a7b8c9d0"))  # có chữ, không số thẻ
    # (SĐT không còn ở đây: luật CARD vẫn bỏ qua vì 10 số < 13, nhưng luật PII MỀM bên dưới bắt nó.)
    # SĐT mẫu trong README API (tin radar): đầu 55 + qua Luhn nhưng 13 số ≠ độ dài Mastercard (16)
    assert not wiki.is_sensitive_note(_note('POST /message/send ( { "to": "5511999999999" } )'))


def test_sensitive_detects_declared_phone_and_id():
    """PII MỀM (#10 vá): SĐT/CCCD VN có TỪ KHOÁ khai báo đứng ngay trước → loại khỏi cloud LLM."""
    assert wiki.is_sensitive_note(_note("Liên hệ: SĐT 0912345678"))
    assert wiki.is_sensitive_note(_note("điện thoại 0912 345 678"))        # nhóm 4-3-3
    assert wiki.is_sensitive_note(_note("ĐT: 090.123.4567"))              # nhóm bằng dấu chấm
    assert wiki.is_sensitive_note(_note("phone: +84912345678"))           # dạng +84
    assert wiki.is_sensitive_note(_note("CCCD: 001199012345"))            # 12 số, mã tỉnh 001
    assert wiki.is_sensitive_note(_note("Zalo 0987123456"))


def test_soft_pii_needs_context_cue_not_just_shape():
    """Số ĐT/CCCD KHÔNG có checksum → bắt theo hình dạng là oan hàng loạt. Đo thật trên 16.660 note:
    chỉ-hình-dạng cho 6 note dính và cả 6 đều oan. Nên PHẢI có từ khoá khai báo mới tính."""
    assert not wiki.is_sensitive_note(_note("ISBN 0323994989 của sách RISC-V"))
    assert not wiki.is_sensitive_note(_note("commit 050899334244"))
    assert not wiki.is_sensitive_note(_note("0987654321 trong tài liệu mẫu yt-dlp"))
    assert not wiki.is_sensitive_note(_note("081024 1312 trong bảng số liệu"))
    assert not wiki.is_sensitive_note(_note("0912345678 không kèm nhãn gì"))
    assert not wiki.is_sensitive_note(_note("phone number format is 10 digits"))
    assert not wiki.is_sensitive_note(_note("tel port 8080 mở sẵn"))


def test_judge_answerable_parse_fail_default(monkeypatch):
    """LLM trả rác (không chữ số): WiCER mặc định 5 (đủ, khỏi lặp); multihop truyền 1 (chưa đủ)."""
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "không rõ lắm")
    assert wiki._judge_answerable("body", "q?") == 5
    assert wiki._judge_answerable("body", "q?", on_parse_fail=1) == 1


def test_judge_answerable_parses_digit(monkeypatch):
    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", lambda *a, **k: "Điểm đánh giá: 4/5")
    assert wiki._judge_answerable("body", "q?", on_parse_fail=1) == 4
