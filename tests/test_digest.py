"""Test digest.py — mock LLM, không cần API key."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain import digest as dig

INBOX_NOTE = """\
---
created: 2026-05-28
tags: [type/capture]
status: draft
confidence: low
last_reviewed: 2026-05-28
---
Học về GraphRAG hôm nay, rất hay.
"""

LLM_RESPONSE = """\
## Tóm tắt Inbox tuần này
- Nghiên cứu GraphRAG

## Note mới đáng chú ý
- [[GraphRAG]]

## Cần xử lý tuần sau
- [ ] Viết atomic note
"""


def _write(p: Path, content: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def test_load_inbox_notes_finds_note(tmp_path: Path):
    vault = tmp_path / "vault"
    _write(vault / "00_Inbox" / "note.md", INBOX_NOTE)
    notes = dig.load_inbox_notes(vault)
    assert len(notes) == 1
    assert "GraphRAG" in notes[0].body


def test_load_inbox_notes_empty(tmp_path: Path):
    notes = dig.load_inbox_notes(tmp_path / "vault")
    assert notes == []


def test_generate_digest_calls_llm(tmp_path: Path):
    vault = tmp_path / "vault"
    _write(vault / "00_Inbox" / "note.md", INBOX_NOTE)
    notes = dig.load_inbox_notes(vault)

    with patch("secondbrain.llm.complete", return_value=LLM_RESPONSE) as mock_llm:
        result = dig.generate_digest(notes, "2026-W22")

    mock_llm.assert_called_once()
    prompt_used = mock_llm.call_args[0][0]
    assert "2026-W22" in prompt_used
    assert "GraphRAG" in prompt_used
    assert result == LLM_RESPONSE


def test_save_digest_creates_file_with_frontmatter(tmp_path: Path):
    vault = tmp_path / "vault"
    path = dig.save_digest(LLM_RESPONSE, "2026-W22", vault)

    assert path.exists()
    assert path.name == "Weekly_Digest_2026-W22.md"
    content = path.read_text(encoding="utf-8")
    assert "created:" in content
    assert "type/digest" in content
    assert "# Weekly Digest — 2026-W22" in content
    assert "GraphRAG" in content


def test_save_digest_overwrites_existing(tmp_path: Path):
    vault = tmp_path / "vault"
    dig.save_digest("old", "2026-W22", vault)
    dig.save_digest(LLM_RESPONSE, "2026-W22", vault)
    content = (vault / "03_Resources" / "Weekly_Digest_2026-W22.md").read_text(encoding="utf-8")
    assert "GraphRAG" in content
