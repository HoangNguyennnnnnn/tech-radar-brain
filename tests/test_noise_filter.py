"""Tests cho noise_filter.py (Phase 12 — Selective Memory Gate)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain.noise_filter import (
    ChunkFilterResult,
    ChunkRelevance,
    FilterReport,
    _parse_classification,
    filter_note_chunks,
    filter_report_to_text,
    filter_vault,
)
from secondbrain.vault_io import Chunk, Note


def _make_note(tmp_path: Path, body: str = "## Section\nContent here") -> Note:
    p = tmp_path / "test_note.md"
    p.write_text(
        "---\ncreated: 2026-01-01\ntags: [domain/test]\nstatus: draft\nconfidence: medium\n---\n"
        + body,
        encoding="utf-8",
    )
    return Note(
        path=p,
        meta={"created": "2026-01-01", "status": "draft", "confidence": "medium"},
        body=body,
    )


def _make_chunk(id_: str, body: str) -> Chunk:
    return Chunk(
        id=id_, heading="Test", body=body, note_title="test_note", note_path="test_note.md"
    )


# ── _parse_classification ─────────────────────────────────────────────────────

def test_parse_classification_personal_signal():
    raw = '{"relevance": "personal_signal", "confidence": 0.9, "reason": "personal decision"}'
    result = _parse_classification("chunk_1", raw)
    assert result.relevance == ChunkRelevance.PERSONAL_SIGNAL
    assert result.confidence == 0.9


def test_parse_classification_boilerplate():
    raw = '{"relevance": "boilerplate", "confidence": 0.85, "reason": "template header"}'
    result = _parse_classification("chunk_2", raw)
    assert result.relevance == ChunkRelevance.BOILERPLATE


def test_parse_classification_fallback_on_invalid_json():
    result = _parse_classification("chunk_3", "not valid json at all")
    assert result.relevance == ChunkRelevance.PERSONAL_SIGNAL
    assert result.confidence == 0.5


# ── filter_note_chunks ────────────────────────────────────────────────────────

def test_dual_layer_keeps_personal_signal(tmp_path: Path):
    note = _make_note(tmp_path)
    chunk_keep = _make_chunk("c1", "Tôi quyết định dùng Neo4j vì scalability.")
    chunk_drop = _make_chunk("c2", "## Template Header")

    with (
        patch("secondbrain.noise_filter.classify_chunk") as mock_classify,
        patch("secondbrain.noise_filter._summarize_dropped", return_value="dropped summary"),
    ):
        mock_classify.side_effect = [
            ChunkFilterResult("c1", ChunkRelevance.PERSONAL_SIGNAL, 0.95, "decision"),
            ChunkFilterResult("c2", ChunkRelevance.BOILERPLATE, 0.9, "template"),
        ]
        kept, noise_summary = filter_note_chunks(note, [chunk_keep, chunk_drop], threshold=0.6)

    assert len(kept) == 1
    assert kept[0].id == "c1"
    assert noise_summary == "dropped summary"


def test_threshold_boundary(tmp_path: Path):
    note = _make_note(tmp_path)
    chunk = _make_chunk("c1", "Some content")

    with patch("secondbrain.noise_filter.classify_chunk") as mock_classify:
        # confidence 0.59 < threshold 0.6 → bỏ
        mock_classify.return_value = ChunkFilterResult(
            "c1", ChunkRelevance.PERSONAL_SIGNAL, 0.59, "below threshold"
        )
        kept, _ = filter_note_chunks(note, [chunk], threshold=0.6)

    assert len(kept) == 0


def test_filter_note_chunks_empty_chunks(tmp_path: Path):
    note = _make_note(tmp_path)
    kept, summary = filter_note_chunks(note, [])
    assert kept == []
    assert summary == ""


# ── filter_vault ──────────────────────────────────────────────────────────────

def test_filter_vault_dry_run(tmp_path: Path):
    """dry_run=True không ghi file."""
    note_path = tmp_path / "note1.md"
    note_path.write_text(
        "---\ncreated: 2026-01-01\ntags: [domain/test]\nstatus: draft\nconfidence: medium\n---\n"
        "## Section\nThis is a personal decision about architecture.",
        encoding="utf-8",
    )

    with patch("secondbrain.noise_filter.filter_note_chunks") as mock_filter:
        mock_filter.return_value = (
            [_make_chunk("c1", "personal decision")],
            "some dropped",
        )
        report = filter_vault(tmp_path, dry_run=True)

    # dry_run=True → _write_noise_summary không gọi → note không thay đổi
    content_after = note_path.read_text(encoding="utf-8")
    assert "noise_summary" not in content_after
    assert isinstance(report, FilterReport)


def test_filter_report_text_format():
    report = FilterReport(total=10, kept=7, dropped=3, drop_rate=0.3)
    text = filter_report_to_text(report)
    assert "10" in text
    assert "7" in text
    assert "70.0%" in text


# ── idempotent ────────────────────────────────────────────────────────────────

def test_idempotent_no_duplicate_summary(tmp_path: Path):
    """Chạy filter 2 lần, frontmatter không duplicate noise_summary."""
    note_path = tmp_path / "note.md"
    note_path.write_text(
        "---\ncreated: 2026-01-01\ntags: [domain/test]\nstatus: draft\nconfidence: medium\n---\n"
        "## A\nContent A",
        encoding="utf-8",
    )
    note = Note(
        path=note_path,
        meta={"created": "2026-01-01", "status": "draft", "confidence": "medium"},
        body="## A\nContent A",
    )

    with patch("secondbrain.noise_filter.filter_note_chunks") as mock_filter:
        mock_filter.return_value = ([], "first summary")

        from secondbrain.noise_filter import _write_noise_summary
        _write_noise_summary(note, "first summary")
        _write_noise_summary(note, "first summary")  # lần 2 — idempotent

    content = note_path.read_text(encoding="utf-8")
    # noise_summary chỉ xuất hiện 1 lần trong frontmatter
    assert content.count("noise_summary") == 1
