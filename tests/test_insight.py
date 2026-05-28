"""Test insight.py — contradictions list/detect + insight generation (mocked LLM)."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

from secondbrain import insight, vault_io

NOTE = """\
---
created: {created}
tags: [type/concept]
status: evergreen
confidence: medium
---
{body}
"""


def _note(
    tmp_path: Path, name: str, body: str = "Body", created: str = "2026-05-28"
) -> vault_io.Note:
    p = tmp_path / f"{name}.md"
    p.write_text(NOTE.format(created=created, body=body), encoding="utf-8")
    return vault_io.load_note(p)


# ── list_existing_contradictions ─────────────────────────────────────────────

def test_list_existing_contradictions_empty():
    session = MagicMock()
    session.run.return_value.data.return_value = []
    assert insight.list_existing_contradictions(session) == []


def test_list_existing_contradictions_parses_rows():
    session = MagicMock()
    session.run.return_value.data.return_value = [
        {"src": "A", "tgt": "B", "r": "A says X, B says not X"},
        {"src": "C", "tgt": "D", "r": ""},
    ]
    pairs = insight.list_existing_contradictions(session)
    assert len(pairs) == 2
    assert pairs[0].src == "A" and pairs[0].tgt == "B"
    assert pairs[0].rationale.startswith("A says")


# ── detect_contradictions ───────────────────────────────────────────────────

def test_detect_contradictions_yes_path(tmp_path: Path):
    _note(tmp_path, "A", "Cloud LLM tốt hơn local LLM.")  # file phải tồn tại để iter_notes thấy
    b = _note(tmp_path, "B", "Local LLM tốt hơn cloud về privacy.")
    session = MagicMock()

    from secondbrain.linking import LinkResult
    fake_related = [LinkResult(note=b, similarity=0.9, strength="strong")]
    with patch("secondbrain.linking.find_related", return_value=fake_related), \
         patch("secondbrain.llm.complete", return_value="Yes\nA và B đánh giá ngược nhau"):
        pairs = insight.detect_contradictions(tmp_path, session, max_notes=1, max_pairs_per_note=1)

    assert len(pairs) == 1
    assert pairs[0].src == "A"
    assert pairs[0].tgt == "B"
    # MERGE Cypher đã được gọi
    assert session.run.called


def test_detect_contradictions_no_path(tmp_path: Path):
    _note(tmp_path, "A", "Note A.")  # cần file tồn tại để iter_notes
    b = _note(tmp_path, "B", "Note B.")
    session = MagicMock()

    from secondbrain.linking import LinkResult
    with patch("secondbrain.linking.find_related",
               return_value=[LinkResult(note=b, similarity=0.9, strength="strong")]), \
         patch("secondbrain.llm.complete", return_value="No"):
        pairs = insight.detect_contradictions(tmp_path, session, max_notes=1, max_pairs_per_note=1)

    assert pairs == []


# ── generate_insight ────────────────────────────────────────────────────────

def test_generate_insight_with_no_session(tmp_path: Path):
    today = date.today()
    _note(tmp_path, "RecentA", "AI Orchestration",
          created=(today - timedelta(days=2)).isoformat())

    with patch("secondbrain.llm.complete", return_value="Bạn đang quan tâm AI."):
        body = insight.generate_insight(tmp_path, session=None, days=14)
    assert "AI" in body


def test_generate_insight_with_session(tmp_path: Path):
    today = date.today()
    _note(tmp_path, "RecentA", "Body about RAG",
          created=(today - timedelta(days=1)).isoformat())

    session = MagicMock()
    from secondbrain.community import Community
    fake_communities = [
        Community(id=1, member_names=["RAG", "Vector Embedding"], summary="Cluster retrieval"),
    ]
    with patch("secondbrain.community.fetch_communities", return_value=fake_communities), \
         patch("secondbrain.llm.complete", return_value="Insight narrative") as mock_llm:
        body = insight.generate_insight(tmp_path, session, days=14)

    # LLM được gọi với prompt chứa community + recent
    args = mock_llm.call_args.args[0]
    assert "RAG" in args
    assert "RecentA" in args
    assert body == "Insight narrative"


def test_save_insight_writes_file(tmp_path: Path):
    out = insight.save_insight("Narrative body", "2026-W22", tmp_path)
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "Narrative body" in text
    assert "tags: [type/insight]" in text
    assert "status: review" in text
