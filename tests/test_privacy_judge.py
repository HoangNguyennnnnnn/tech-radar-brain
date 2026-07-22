"""Khắc phục điểm yếu: is_sensitive_note quét NỘI DUNG (#10) + _judge_answerable parse-fail (#7)."""
from __future__ import annotations

from pathlib import Path

import secondbrain.wiki as wiki
from secondbrain.vault_io import Note


def _note(body: str, meta: dict | None = None, path: str = "vault/_Wiki/x.md") -> Note:
    return Note(Path(path), meta or {}, body)


def test_sensitive_detects_secret_in_body():
    """Note QUÊN gắn nhãn nhưng body chứa khoá thật → vẫn bị loại khỏi cloud."""
    assert wiki.is_sensitive_note(_note("khoá: sk-abcdefghijklmnopqrstuvwxyz012345"))
    assert wiki.is_sensitive_note(_note("token: ghp_" + "a" * 36))
    assert wiki.is_sensitive_note(_note("-----BEGIN RSA PRIVATE KEY-----\nMIIE...\n-----END"))
    assert wiki.is_sensitive_note(_note("password = hunter2example123"))
    assert wiki.is_sensitive_note(_note("cấu hình api_key: AIza" + "B" * 35))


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
    assert not wiki.is_sensitive_note(_note("SĐT 0912345678 gọi lúc 9h"))    # 10 số < 13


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
