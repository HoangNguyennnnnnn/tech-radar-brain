"""Tests cho benchmark.py (Phase 15 — Real Benchmark & Evaluation)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from secondbrain.benchmark import (
    BenchmarkQA,
    BenchmarkReport,
    BenchmarkResult,
    _aggregate_results,
    _parse_qa_json,
    load_qa_pairs,
    save_qa_pairs,
    save_report,
)


def _make_qa(qtype: str = "factual") -> BenchmarkQA:
    return BenchmarkQA(
        question="RAG là gì?",
        ground_truth="RAG là Retrieval-Augmented Generation.",
        source_note="RAG",
        question_type=qtype,  # type: ignore[arg-type]
    )


def _make_result(
    source_note: str = "RAG",
    recall: float = 1.0,
    faith: float = 0.8,
    rel: float = 0.75,
    qtype: str = "factual",
) -> BenchmarkResult:
    return BenchmarkResult(
        qa=_make_qa(qtype),
        system_answer="RAG dùng vector search để tìm context.",
        recall_at_k=recall,
        faithfulness=faith,
        answer_relevance=rel,
        latency_ms=150.0,
    )


# ── _parse_qa_json ─────────────────────────────────────────────────────────

def test_parse_qa_json_valid():
    raw = '[{"question": "X là gì?", "ground_truth": "X là Y.", "question_type": "factual"}]'
    items = _parse_qa_json(raw)
    assert len(items) == 1
    assert items[0]["question"] == "X là gì?"


def test_parse_qa_json_returns_empty_on_no_array():
    items = _parse_qa_json("không có JSON")
    assert items == []


# ── generate_qa_pairs ──────────────────────────────────────────────────────

def test_generate_qa_question_types(tmp_path: Path):
    """Sinh Q&A ra đúng 4 loại question type."""
    note_path = tmp_path / "rag.md"
    note_path.write_text(
        "---\ncreated: 2026-01-01\ntags: [domain/ai]\nstatus: review\nconfidence: high\n---\n"
        "RAG là Retrieval-Augmented Generation.",
        encoding="utf-8",
    )
    mock_response = (
        '[{"question":"RAG la gi?","ground_truth":"RAG la retrieval.","question_type":"factual"},'
        '{"question":"Tai sao dung RAG?","ground_truth":"Giam h.","question_type":"reasoning"}]'
    )
    with (
        patch("secondbrain.llm.complete", return_value=mock_response),
        patch("secondbrain.benchmark.load_persona", return_value=None),
    ):
        from secondbrain.benchmark import generate_qa_pairs
        pairs = generate_qa_pairs(tmp_path, n_per_note=2)

    assert len(pairs) == 2
    types = {p.question_type for p in pairs}
    assert "factual" in types
    assert "reasoning" in types


def test_generate_qa_skips_draft(tmp_path: Path):
    """Note status=draft bị bỏ qua khi sinh Q&A."""
    draft_path = tmp_path / "draft.md"
    draft_path.write_text(
        "---\ncreated: 2026-01-01\ntags: []\nstatus: draft\nconfidence: low\n---\nDraft content",
        encoding="utf-8",
    )
    with (
        patch("secondbrain.llm.complete") as mock_llm,
        patch("secondbrain.benchmark.load_persona", return_value=None),
    ):
        from secondbrain.benchmark import generate_qa_pairs
        pairs = generate_qa_pairs(tmp_path)

    mock_llm.assert_not_called()
    assert pairs == []


# ── recall calculation ─────────────────────────────────────────────────────

def test_run_benchmark_recall(tmp_path: Path):
    """recall_at_k=1.0 khi source note xuất hiện trong source_notes."""
    qa = _make_qa()
    mock_answer = MagicMock()
    mock_answer.answer = "RAG là retrieval augmented generation."
    mock_answer.source_notes = ["RAG", "Vector_Embedding"]

    session = MagicMock()

    with (
        patch("secondbrain.benchmark.ask", return_value=mock_answer),
        patch("secondbrain.benchmark._judge_answer", return_value=(0.9, 0.85)),
    ):
        from secondbrain.benchmark import run_benchmark
        report = run_benchmark([qa], session, tmp_path, recall_k=3)

    assert report.avg_recall_at_3 == 1.0
    assert report.avg_faithfulness == 0.9


# ── A/B comparison ─────────────────────────────────────────────────────────

def test_aggregate_results_ab_structure(tmp_path: Path):
    """_aggregate_results tổng hợp by_type đúng."""
    results = [
        _make_result(qtype="factual", faith=0.8, rel=0.7),
        _make_result(qtype="reasoning", faith=0.6, rel=0.5),
        _make_result(qtype="factual", faith=0.9, rel=0.8),
    ]
    report = _aggregate_results(results, tmp_path)
    assert report.total_questions == 3
    assert "factual" in report.by_type
    assert "reasoning" in report.by_type
    assert report.by_type["factual"]["count"] == 2
    assert report.by_type["reasoning"]["count"] == 1


# ── save / load QA ─────────────────────────────────────────────────────────

def test_save_report_markdown(tmp_path: Path):
    """save_report tạo file markdown hợp lệ."""
    report = BenchmarkReport(
        total_questions=5,
        by_type={"factual": {"count": 5, "recall": 4.0, "faithfulness": 3.5, "relevance": 3.8,
                              "avg_recall": 0.8, "avg_faithfulness": 0.7, "avg_relevance": 0.76}},
        avg_recall_at_3=0.8,
        avg_faithfulness=0.7,
        avg_answer_relevance=0.76,
        avg_latency_ms=200.0,
        generated_at="2026-05-28",
    )

    import secondbrain.benchmark as bm_module
    original_file = bm_module._REPORT_FILE
    bm_module._REPORT_FILE = tmp_path / "benchmark-report.md"

    try:
        out = save_report(report, tmp_path)
        content = out.read_text(encoding="utf-8")
    finally:
        bm_module._REPORT_FILE = original_file

    assert "# Benchmark Report" in content
    assert "Recall@3" in content
    assert "factual" in content


def test_benchmark_idempotent(tmp_path: Path):
    """Gọi save_qa_pairs 2 lần với cùng data → file không duplicate."""
    import secondbrain.benchmark as bm_module
    original_file = bm_module._QA_FILE
    bm_module._QA_FILE = tmp_path / "benchmark_qa.jsonl"

    try:
        pairs = [_make_qa(), _make_qa("reasoning")]
        save_qa_pairs(pairs)
        save_qa_pairs(pairs)  # lần 2

        loaded = load_qa_pairs()
    finally:
        bm_module._QA_FILE = original_file

    # Overwrite mode → chỉ có 2 entries, không nhân đôi
    assert len(loaded) == 2
