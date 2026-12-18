"""Phần không cần LLM của scripts/sliders_pilot/pilot.py: đọc paper, gom file, chấm điểm, BM25."""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "sliders_pilot", ROOT / "scripts" / "sliders_pilot" / "pilot.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

NOTE = """---
source: https://arxiv.org/abs/{id}
---
# {title}

Abstract: {abstract} Comments: 12 pages. Subjects: cs.AI. Cite as: arXiv:{id}
"""


def _vault(tmp_path: Path) -> Path:
    inbox = tmp_path / "00_Inbox"
    inbox.mkdir(parents=True)
    rows = [
        ("2601.00001", "TRACE: A Governance Framework", "We study governance. " * 20),
        ("2601.00002", "Kani: A Model Checker for Rust", "Kani operates in production CI. " * 20),
        ("2601.00003", "Customer Support Agents at Scale",
         "We deploy a customer support agent. " * 20),
    ]
    for i, (pid, title, ab) in enumerate(rows):
        (inbox / f"2026-01-0{i + 1}_arxiv_{pid}.md").write_text(
            NOTE.format(id=pid, title=title, abstract=ab), encoding="utf-8")
    # bản trùng ID, tóm tắt ngắn hơn → phải bị bỏ
    (inbox / "2026-01-09_radar_dup.md").write_text(
        NOTE.format(id="2601.00002", title="Kani", abstract="short"), encoding="utf-8")
    return tmp_path


def test_load_papers_dedupes_and_strips_arxiv_boilerplate(tmp_path):
    papers = P.load_papers(_vault(tmp_path))
    assert [p["arxiv"] for p in papers] == ["2601.00001", "2601.00002", "2601.00003"]
    kani = papers[1]
    assert kani["title"].startswith("Kani:") and "Subjects:" not in kani["abstract"]


def test_export_packs_groups_papers(tmp_path):
    papers = P.load_papers(_vault(tmp_path))
    files = P.export_packs(papers, tmp_path / "docs", pack=2)
    assert len(files) == 2
    text = files[0].read_text(encoding="utf-8")
    assert text.count("## ") == 2 and "arXiv ID: 2601.00001" in text


def test_scoring_ids_titles_and_case_sensitive_short_names(tmp_path):
    papers = P.load_papers(_vault(tmp_path))
    q = {"type": "list", "required": ["2601.00002", "2601.00003"], "optional": ["2601.00001"]}
    # ID có hậu tố phiên bản + tên ngắn 1 từ đúng hoa/thường; "trace-backed" ≠ TRACE
    sc = P.score_answer(q, "Kani (2601.00003v2) are deployed; a trace-backed audit", papers)
    assert sc["r"] == 1.0 and sc["p"] == 1.0 and sc["wrong"] == []
    sc = P.score_answer(q, "Only TRACE and 2601.00003.", papers)  # optional: không bị trừ
    assert sc["p"] == 1.0 and sc["r"] == 0.5
    wrong = P.score_answer({"type": "list", "required": ["2601.00002"]}, "2601.00001", papers)
    assert wrong["f1"] == 0.0 and wrong["wrong"] == ["2601.00001"]


def test_count_question_ignores_arxiv_ids():
    q = {"type": "count", "accept": [12, 13]}
    assert P.score_answer(q, "Papers 2607.26075 and others: 12 papers in total.", [])["ok"]
    assert P.first_count("Roughly 3.5 then 7") == 7
    assert not P.score_answer(q, "none", [])["ok"]


def test_bm25_prefers_matching_paper(tmp_path):
    papers = P.load_papers(_vault(tmp_path))
    top = P.bm25_top(papers, "Which papers are about customer support?", k=1)
    assert top[0]["arxiv"] == "2601.00003"


def test_report_decision_and_gold_file(tmp_path):
    papers = P.load_papers(_vault(tmp_path))
    gold = {"questions": [{"id": "q", "type": "list", "required": ["2601.00003"]},
                          {"id": "c", "type": "count", "accept": [1]}]}
    res = {"model": "m", "seconds": {}, "answers": {
        "sliders": {"q": "2601.00003", "c": "1"},
        "full_context": {"q": "2601.00003", "c": "2"},
        "rag": {"q": "nothing", "c": "1"}}}
    rep = P.report(res, papers, gold)
    assert "ĐẠT → mở rộng" in rep and "đếm 1 (đúng)" in rep
    real = json.loads(P.GOLD.read_text(encoding="utf-8"))
    ids = {p["arxiv"] for p in real["papers"]}
    assert len(ids) == 83
    for qq in real["questions"]:
        assert set(qq.get("required", [])) <= ids and set(qq.get("optional", [])) <= ids
        assert not set(qq.get("required", [])) & set(qq.get("optional", []))


def test_creds_default_to_the_vault_gemini(monkeypatch):
    for k in ("SLIDERS_PROVIDER", "SLIDERS_MODEL", "SLIDERS_MODEL_MINI", "OPENAI_BASE_URL",
              "OPENAI_API_KEY", "GOOGLE_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setenv("SB_LLM_MODEL", "gemini/gemini-3.6-flash")
    base, key, model, mini = P.creds()
    assert base == P.GEMINI_BASE and key == "k"
    assert (model, mini) == ("gemini-3.6-flash", "gemini-3.5-flash-lite")
    monkeypatch.setenv("SLIDERS_PROVIDER", "openai")            # endpoint khác vẫn chọn được
    monkeypatch.setenv("OPENAI_BASE_URL", "http://localhost:11434/v1/")
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    monkeypatch.setenv("SLIDERS_MODEL", "qwen3")
    assert P.creds() == ("http://localhost:11434/v1", "x", "qwen3", "qwen3")
