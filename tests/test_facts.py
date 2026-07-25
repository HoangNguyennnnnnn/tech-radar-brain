"""Tests for 2-phase ingest (chunk → extract facts → compile)."""
from __future__ import annotations

from pathlib import Path

from secondbrain import facts, wiki


def test_chunk_text_respects_max_and_overlap():
    body = ("Paragraph one.\n\n" * 50) + ("Paragraph two end.\n\n" * 50)
    chunks = facts.chunk_text(body, max_chars=200, overlap=40, max_chunks=10)
    assert 2 <= len(chunks) <= 10
    assert all(len(c) <= 240 for c in chunks)  # slight slack for boundary


def test_parse_facts_json_fence_and_fallback():
    raw = '```json\n[{"entity":"iMF","fact":"FID 1.72 on ImageNet.","category":"metric"}]\n```'
    got = facts._parse_facts_json(raw)
    assert got and got[0]["entity"] == "iMF" and "1.72" in got[0]["fact"]
    lines = facts._parse_facts_json("- MeanFlow learns average velocity fields over time.")
    assert lines and "MeanFlow" in lines[0]["fact"]


def test_ingest_two_phase_extract_then_compile(tmp_path: Path, monkeypatch):
    raw = tmp_path / "00_Inbox"
    raw.mkdir(parents=True, exist_ok=True)
    # Body dài → auto two_phase (≥2500).
    long = (
        "# Paper\n\nImproved MeanFlow reaches FID 1.72 on ImageNet 256.\n\n"
        + ("More context about flow matching and CFG conditioning. " * 80)
    )
    src = raw / "imf.md"
    src.write_text(f"---\ntags: []\n---\n{long}", encoding="utf-8")
    import secondbrain.llm as llm

    def fake(prompt, **kwargs):
        if "Trích MỌI fact" in prompt or "JSON array" in prompt:
            return (
                '[{"entity":"iMF","fact":"iMF đạt FID 1.72 trên ImageNet 256.",'
                '"category":"metric"}]'
            )
        if "Sinh 1 câu hỏi kiểm tra" in prompt:
            return "iMF đạt FID bao nhiêu?"
        if "Chấm điểm" in prompt:
            return "5" if "1.72" in prompt else "2"
        if "Fact nào bị thiếu" in prompt:
            return "- iMF đạt FID 1.72 trên ImageNet 256."
        if "FACTS (ràng buộc" in prompt or "BẮT BUỘC giữ" in prompt:
            return (
                "=== PAGE: Improved MeanFlow (iMF) ===\n"
                "iMF đạt FID 1.72 trên ImageNet 256 với 1-NFE.\n"
            )
        return "=== PAGE: Improved MeanFlow (iMF) ===\niMF one-step generation.\n"

    monkeypatch.setattr(llm, "complete", fake)
    res = wiki.ingest(tmp_path, src, verify=True, two_phase=True)
    assert res["two_phase"] is True
    assert res["n_facts"] >= 1
    assert res["action"] != "failed"
    body = Path(res["page"]).read_text(encoding="utf-8")
    assert "1.72" in body
    # Fact list bền
    saved = facts.load_source_facts(tmp_path, wiki._ledger_key(tmp_path, src))
    assert saved and "1.72" in saved[0]["fact"]


def test_coverage_flags_missing_number_and_formula():
    fx = [
        {"fact": "iMF đạt FID 1.72 trên ImageNet 256.", "category": "metric"},
        {"fact": "Mô hình học trường vận tốc trung bình $V_\theta$.", "category": "method"},
        {"fact": "Kiến trúc dùng transformer chuẩn.", "category": "claim"},
    ]
    pages = "iMF là mô hình dùng transformer chuẩn. Học trường vận tốc $V_\theta$."  # THIẾU 1.72
    covered, missing = facts.coverage(fx, pages)
    assert covered == 2 and len(missing) == 1
    assert "1.72" in missing[0]["fact"]                    # đúng fact metric bị rụng


def test_coverage_all_present_when_numbers_and_words_in_pages():
    fx = [{"fact": "FID 1.72 đạt được với 256 bước.", "category": "metric"}]
    covered, missing = facts.coverage(fx, "Kết quả: FID 1.72 sau 256 bước lấy mẫu.")
    assert covered == 1 and missing == []


def test_extract_facts_anchors_topic_and_skips_examples(monkeypatch):
    # Root-fix off-topic: prompt neo CHỦ ĐỀ + dặn BỎ QUA ví dụ minh hoạ (vd Mexican War trong CoVe).
    seen = {}

    def fake(prompt, **k):
        seen["p"] = prompt
        return "[]"

    import secondbrain.llm as llm
    monkeypatch.setattr(llm, "complete", fake)
    facts.extract_facts("Nội dung tài liệu. " * 80, source_title="Chain-of-Verification")
    assert "Chain-of-Verification" in seen["p"]              # neo chủ đề
    assert "BỎ QUA" in seen["p"] and "minh hoạ" in seen["p"]  # lọc ví dụ off-topic
