"""Cập nhật tri thức = SỬA TẠI CHỖ (OKF) có cổng 0-LLM, không nối '## Cập nhật [ngày]'."""

from __future__ import annotations

from pathlib import Path

import pytest
from secondbrain import wiki

OLD = (
    "## Tổng quan\n\nMemGPT phân tầng bộ nhớ, tham chiếu [[Letta]]. Ngữ cảnh chính 8192 token.\n\n"
    "## Kết quả\n\nTrên DMR đạt 93.4% độ chính xác so với 35.3% của baseline.\n"
)


def _page(vault: Path, title: str, body: str) -> Path:
    wiki.write_page(vault, title, body, page_type="concept")
    wiki.write_page(vault, "Letta", "Framework agent có bộ nhớ.", page_type="concept")
    return vault / "_Wiki" / f"{title}.md"


@pytest.fixture
def fake_llm(monkeypatch):
    import secondbrain.llm as llm

    box = {"out": "", "calls": 0}

    def fake(prompt, **kw):
        box["calls"] += 1
        box["prompt"] = prompt
        if isinstance(box["out"], Exception):
            raise box["out"]
        return box["out"]

    monkeypatch.setattr(llm, "complete", fake)
    return box


# ── cổng 0-LLM ────────────────────────────────────────────────────────────────────────────────
def test_guard_accepts_faithful_rewrite():
    new = OLD.replace("8192 token.", "8192 token, mở rộng bằng bộ nhớ ngoài (archival).")
    assert wiki.rewrite_guard(OLD, new, new_info="mở rộng bằng bộ nhớ ngoài") is None


@pytest.mark.parametrize("bad,why", [
    (OLD.replace("35.3% của baseline", "baseline cũ hơn nhiều"), "rơi số"),
    (OLD.replace("93.4%", "97.1%"), "số"),                                   # bịa số
    (OLD.replace("[[Letta]]", "Letta"), "link"),
    (OLD + "\n## Cập nhật [2026-12-03]\n\nthêm.\n", "Cập nhật"),
    ("## Tổng quan\n\nMemGPT 8192 93.4% 35.3% [[Letta]].\n", "co ngắn"),
])
def test_guard_blocks_lossy_rewrite(bad, why):
    reason = wiki.rewrite_guard(OLD, bad)
    assert reason and why in reason


def test_guard_allows_dropping_contradicted_claim():
    new = OLD.replace("35.3%", "36.0%")
    assert wiki.rewrite_guard(OLD, new, new_info="baseline 36.0%",
                              allow_drop="baseline 35.3%") is None


# ── integrate_page / merge_page(integrate=True) ──────────────────────────────────────────────
def test_integrate_rewrites_in_place_no_update_section(tmp_path, fake_llm):
    pf = _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = OLD.replace("8192 token.", "8192 token; trang ngoài lưu ở archival storage.")
    res = wiki.merge_page(tmp_path, "MemGPT", "Trang ngoài lưu ở archival storage.",
                          sources=["src-b"], integrate=True)
    assert res["action"] == "integrated"
    text = pf.read_text(encoding="utf-8")
    assert "archival storage" in text and "Cập nhật [" not in text
    assert "src-b" in text                                           # sources hợp nhất
    log = wiki.log_path(tmp_path).read_text(encoding="utf-8")
    assert "**Update**" in log


def test_integrate_noop_when_nothing_new(tmp_path, fake_llm):
    _page(tmp_path, "MemGPT", OLD)
    res = wiki.merge_page(tmp_path, "MemGPT", "Ngữ cảnh chính 8192 token.", integrate=True)
    assert res["action"] == "noop" and fake_llm["calls"] == 0


def test_integrate_rejected_falls_back_to_append(tmp_path, fake_llm):
    pf = _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = "## Tổng quan\n\nMemGPT tóm tắt quá ngắn, archival storage."   # mất số/link
    res = wiki.merge_page(tmp_path, "MemGPT", "Trang ngoài lưu ở archival storage.",
                          integrate=True)
    assert res["action"] == "merged" and res["integrate_rejected"]
    text = pf.read_text(encoding="utf-8")
    assert "93.4%" in text and "archival storage" in text            # không mất tin nào


def test_integrate_llm_error_falls_back(tmp_path, fake_llm):
    _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = RuntimeError("quota")
    res = wiki.merge_page(tmp_path, "MemGPT", "Trang ngoài lưu ở archival storage.",
                          integrate=True)
    assert res["action"] == "merged" and "LLM lỗi" in res["integrate_rejected"]


def test_integrate_contradiction_replaces_claim_and_logs(tmp_path, fake_llm):
    pf = _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = OLD.replace("35.3%", "36.0%")
    res = wiki.merge_page(tmp_path, "MemGPT", "Baseline thực tế đạt 36.0%.",
                          contradicts="baseline 35.3%", integrate=True)
    assert res["action"] == "integrated"
    assert "35.3%" not in pf.read_text(encoding="utf-8")
    assert "35.3%" in wiki.log_path(tmp_path).read_text(encoding="utf-8")


# ── di trú: gộp mục 'Cập nhật [ngày]' cũ ──────────────────────────────────────────────────────
def test_fold_update_sections_dry_run_then_apply(tmp_path, fake_llm):
    legacy = OLD + "\n## Cập nhật [2026-12-02]\n\nCó thêm archival storage.\n"
    pf = _page(tmp_path, "MemGPT", legacy)
    assert wiki.pages_with_update_sections(tmp_path) == ["MemGPT"]
    fake_llm["out"] = OLD.replace("8192 token.", "8192 token, cộng archival storage.")
    rows = wiki.fold_update_sections(tmp_path)
    assert rows[0]["action"] == "would_fold"
    assert "Cập nhật [2026-12-02]" in pf.read_text(encoding="utf-8")   # DRY-RUN không ghi
    rows = wiki.fold_update_sections(tmp_path, apply=True)
    assert rows[0]["action"] == "folded"
    assert wiki.pages_with_update_sections(tmp_path) == []


def test_fold_rejects_when_update_content_lost(tmp_path, fake_llm):
    legacy = OLD + "\n## Cập nhật [2026-12-02]\n\nPhiên bản 2 đạt 97.0% trên DMR.\n"
    pf = _page(tmp_path, "MemGPT", legacy)
    fake_llm["out"] = OLD + "\nPhiên bản 2 cải thiện rõ trên DMR.\n"   # bỏ mất 97.0%
    rows = wiki.fold_update_sections(tmp_path, apply=True)
    assert rows[0]["action"] == "rejected" and "97.0" in rows[0]["reason"]
    assert "97.0%" in pf.read_text(encoding="utf-8")


# ── MCP ───────────────────────────────────────────────────────────────────────────────────────
def test_mcp_wiki_update_delegated_returns_integrate_required(tmp_path, monkeypatch):
    from secondbrain.mcp_server import MCPServer

    monkeypatch.setenv("SB_MCP_CLIENT", "cursor")
    server = MCPServer(vault_path=tmp_path)
    pf = _page(tmp_path, "MemGPT", OLD)
    res = server.wiki_update("MemGPT", "Có archival storage.")
    assert res["action"] == "integrate_required"
    assert "93.4%" in res["current_body"] and "wiki_save" in res["instructions"]
    assert "archival" not in pf.read_text(encoding="utf-8")            # chưa ghi gì


def test_mcp_wiki_save_warns_when_rewrite_drops_numbers(tmp_path, monkeypatch):
    from secondbrain.mcp_server import MCPServer

    monkeypatch.delenv("SB_MCP_CLIENT", raising=False)
    server = MCPServer(vault_path=tmp_path)
    _page(tmp_path, "MemGPT", OLD)
    res = server.wiki_save("MemGPT", OLD.replace(" so với 35.3% của baseline", "") + "\nthêm ý.")
    assert "rewrite_warning" in res and "35.3" in res["rewrite_warning"]


# ── trang quá dài → tách trang con, không phình ────────────────────────────────────────────────
def test_append_fallback_spills_to_child_when_page_full(tmp_path, fake_llm, monkeypatch):
    from secondbrain.wiki import memory

    monkeypatch.setattr(memory, "MAX_PAGE_CHARS", len(OLD) + 40)
    pf = _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = RuntimeError("quota")                          # ép lùi về nhánh nối thêm
    res = wiki.merge_page(tmp_path, "MemGPT",
                          "## Bộ nhớ lưu trữ\n\nArchival storage giữ toàn bộ lịch sử hội thoại "
                          "và tài liệu ngoài, truy hồi qua hàm gọi.", integrate=True)
    assert res["action"] == "spilled" and res["title"] == "MemGPT — Bộ nhớ lưu trữ"
    parent = pf.read_text(encoding="utf-8")
    assert "[[MemGPT — Bộ nhớ lưu trữ]]" in parent and "Cập nhật [" not in parent
    child = (tmp_path / "_Wiki" / "MemGPT — Bộ nhớ lưu trữ.md").read_text(encoding="utf-8")
    assert "[[MemGPT]]" in child and "Archival storage" in child


def test_integrate_rejects_oversized_rewrite(tmp_path, fake_llm, monkeypatch):
    from secondbrain.wiki import memory

    monkeypatch.setattr(memory, "MAX_PAGE_CHARS", len(OLD) + 10)
    _page(tmp_path, "MemGPT", OLD)
    fake_llm["out"] = OLD + "\nArchival storage giữ lịch sử dài hạn của agent.\n"
    res = wiki.integrate_page(tmp_path, "MemGPT", "Archival storage giữ lịch sử dài hạn.")
    assert res["action"] == "rejected" and "oversized" in res["reason"]


# ── dedupe radar có giám khảo LLM ─────────────────────────────────────────────────────────────
def test_judged_dedupe_merges_only_confirmed_pairs(tmp_path, monkeypatch):
    from secondbrain import radar
    from secondbrain.radar import topics

    def _p(s, k, d):
        return {"score": s, "keep": k, "keep_stem": f"Radar — {k}",
                "drop": d, "drop_stem": f"Radar — {d}"}

    pairs = [_p(0.96, "A", "B"), _p(0.95, "A", "C"), _p(0.94, "B", "D")]
    monkeypatch.setattr(topics, "topic_dupes", lambda v, threshold: pairs)
    verdict = {("Radar — A", "Radar — B"): True, ("Radar — A", "Radar — C"): False,
               ("Radar — A", "Radar — D"): True}
    seen = []
    monkeypatch.setattr(topics, "judge_same_topic",
                        lambda v, a, b: (seen.append((a, b)) or verdict[(a, b)], "x"))
    merged = []
    monkeypatch.setattr(topics, "merge_topics",
                        lambda v, k, d, apply: merged.append((k, d)) or {"keep": k})
    rows = radar.judged_dedupe(tmp_path, apply=True)
    assert merged == [("Radar — A", "Radar — B"), ("Radar — A", "Radar — D")]
    assert ("Radar — A", "Radar — D") in seen                       # B đã gộp vào A → D trỏ về A
    assert [r["same"] for r in rows] == [True, False, True]


def test_judged_page_dedupe_merges_only_same(tmp_path, monkeypatch):
    from secondbrain.wiki import retrieval

    wiki.write_page(tmp_path, "RAG", "Retrieval augmented generation truy hồi rồi sinh.",
                    page_type="concept")
    wiki.write_page(tmp_path, "Retrieval-Augmented Generation",
                    "RAG: truy hồi tài liệu rồi sinh câu trả lời.", page_type="concept")
    wiki.write_page(tmp_path, "Self-RAG", "Biến thể RAG tự phản tỉnh.", page_type="concept")
    monkeypatch.setattr(retrieval, "find_duplicates", lambda v, threshold: [
        {"score": 0.95, "keep": "RAG", "drop": "Retrieval-Augmented Generation"},
        {"score": 0.93, "keep": "RAG", "drop": "Self-RAG"}])
    import secondbrain.llm as llm

    monkeypatch.setattr(llm, "complete", lambda p, **k:
                        "KHÁC — cha con" if "Self-RAG" in p else "CÙNG — cùng khái niệm")
    rows = wiki.judged_page_dedupe(tmp_path, apply=True)
    assert [r["same"] for r in rows] == [True, False]
    assert not (tmp_path / "_Wiki" / "Retrieval-Augmented Generation.md").exists()
    assert (tmp_path / "_Wiki" / "Self-RAG.md").exists()
