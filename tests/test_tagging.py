"""Test tagging.py — LLM mock để không cần API key."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain import tagging, vault_io

NOTE_BODY = """\
---
created: 2026-05-28
tags: [type/capture]
status: draft
confidence: low
last_reviewed: 2026-05-28
---
Hôm nay tìm hiểu về RAG và GraphRAG để áp dụng vào dự án.
"""

LLM_JSON = (
    '[{"tag": "domain/ai-retrieval", "reason": "note về RAG"},'
    ' {"tag": "type/learning", "reason": "ghi chú học tập"}]'
)
LLM_JUNK = 'Đây là câu trả lời không đúng định dạng.'
LLM_FENCED = '```json\n[{"tag": "domain/ai-retrieval", "reason": "ok"}]\n```'


def _write(p: Path, content: str) -> Path:
    p.write_text(content, encoding="utf-8")
    return p


def test_collect_tags_returns_unique_sorted(tmp_path: Path):
    (tmp_path / "_Atomic").mkdir()
    _write(tmp_path / "_Atomic" / "a.md", NOTE_BODY)
    tags = tagging.collect_tags(tmp_path)
    assert "type/capture" in tags
    assert tags == sorted(set(tags))


def test_suggest_tags_parses_valid_json(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path / "n.md", NOTE_BODY))
    with patch("secondbrain.llm.complete", return_value=LLM_JSON):
        result = tagging.suggest_tags(note, ["type/capture"])
    assert len(result) == 2
    assert result[0].tag == "domain/ai-retrieval"
    assert "RAG" in result[0].reason


def test_suggest_tags_tolerates_fenced_json(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path / "n.md", NOTE_BODY))
    with patch("secondbrain.llm.complete", return_value=LLM_FENCED):
        result = tagging.suggest_tags(note, [])
    assert len(result) == 1
    assert result[0].tag == "domain/ai-retrieval"


def test_suggest_tags_returns_empty_on_junk(tmp_path: Path):
    note = vault_io.load_note(_write(tmp_path / "n.md", NOTE_BODY))
    with patch("secondbrain.llm.complete", return_value=LLM_JUNK):
        result = tagging.suggest_tags(note, [])
    assert result == []


def test_apply_tags_merges_into_frontmatter(tmp_path: Path):
    p = _write(tmp_path / "n.md", NOTE_BODY)
    note = vault_io.load_note(p)
    tagging.apply_tags(note, ["domain/ai-retrieval", "type/learning"])
    updated = vault_io.load_note(p)
    assert "domain/ai-retrieval" in updated.tags
    assert "type/capture" in updated.tags  # tag cũ vẫn còn
    assert updated.tags == sorted(set(updated.tags))
