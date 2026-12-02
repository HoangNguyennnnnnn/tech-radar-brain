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


# ── Phase 2 ĐỆ QUY (RLM, NeurIPS 2026) ───────────────────────────────────────────────────
def test_parse_plan_assigns_each_fact_once_and_sweeps_leftovers_to_anchor():
    raw = ('```json\n[{"title": "Anchor", "role": "anchor", "facts": [1, 2]},'
           '{"title": "Con A", "role": "sub", "facts": [2, 3, 99, "x"]},'
           '{"title": "anchor", "facts": [4]}, {"title": "Rỗng", "facts": []}]\n```')
    plan = facts.parse_plan(raw, 5)
    assert [p["title"] for p in plan] == ["Anchor", "Con A"]      # trùng tên + trang rỗng bị bỏ
    assert plan[0]["facts"] == [1, 2, 4, 5] and plan[1]["facts"] == [3]
    assert facts.parse_plan("không phải json", 5) == []


def _many_facts(n: int) -> list[dict]:
    return [{"entity": f"E{i}", "fact": f"Fact số {i} đạt {i}.5% trên bench", "category": "metric"}
            for i in range(1, n + 1)]


def test_synthesize_from_facts_recursive_gives_each_page_only_its_facts(monkeypatch):
    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    calls: list[str] = []

    def fake(prompt: str, **_kw) -> str:
        calls.append(prompt)
        if "Bạn lập DÀN TRANG" in prompt:
            return ('[{"title": "Chủ đề chính", "role": "anchor", "facts": [1, 2]},'
                    ' {"title": "Khái niệm con", "role": "sub", "facts": [3]}]')
        title = prompt.split("«", 1)[1].split("»", 1)[0]
        return f"Thân trang {title}."

    monkeypatch.setattr(llm, "complete", fake)
    fs = _many_facts(facts.RECURSIVE_MIN_FACTS)
    pages = ingestion._synthesize_from_facts(fs, ["Trang cũ"], ["pin quan trọng"], "fb")
    assert [t for t, _ in pages] == ["Chủ đề chính", "Khái niệm con"]
    assert len(calls) == 3                                     # 1 dàn trang + 2 lời gọi con
    sub = next(c for c in calls if "«Khái niệm con»" in c)
    assert "Fact số 3 " in sub and "Fact số 1 " not in sub     # lời gọi con chỉ thấy fact của nó
    anchor = next(c for c in calls if "«Chủ đề chính»" in c)
    assert "pin quan trọng" in anchor and "Fact số 40 " in anchor   # pin + fact sót → Anchor
    assert "[[Khái niệm con]]" in anchor                        # nối được trang cùng đợt


def test_synthesize_from_facts_falls_back_to_single_call(monkeypatch):
    import secondbrain.llm as llm
    from secondbrain.wiki import ingestion

    calls: list[str] = []

    def fake(prompt: str, **_kw) -> str:
        calls.append(prompt)
        if "Bạn lập DÀN TRANG" in prompt:
            return "xin lỗi, không lập được"
        return "=== PAGE: Một trang ===\nThân."

    monkeypatch.setattr(llm, "complete", fake)
    pages = ingestion._synthesize_from_facts(_many_facts(45), [], [], "fb")
    assert [t for t, _ in pages] == ["Một trang"] and len(calls) == 2
    calls.clear()
    ingestion._synthesize_from_facts(_many_facts(5), [], [], "fb")   # ít fact: 1 lời gọi như cũ
    assert len(calls) == 1 and "Bạn lập DÀN TRANG" not in calls[0]
