"""Tests cho persona.py (Phase 13 — Persona Synthesis Layer)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain.persona import (
    PersonaProfile,
    PersonaSignal,
    _parse_signals,
    extract_persona_signals,
    load_persona,
    save_persona,
    synthesize_persona,
)
from secondbrain.vault_io import Note


def _make_note(tmp_path: Path, body: str, status: str = "review") -> Note:
    p = tmp_path / "note.md"
    fm = (
        f"---\ncreated: 2026-01-01\ntags: [domain/test]\n"
        f"status: {status}\nconfidence: medium\n---\n"
    )
    p.write_text(
        fm + body,
        encoding="utf-8",
    )
    return Note(
        path=p,
        meta={"created": "2026-01-01", "status": status, "confidence": "medium"},
        body=body,
    )


# ── _parse_signals ────────────────────────────────────────────────────────────

def test_parse_signals_decision():
    raw = (
        '[{"signal_type": "decision", "content": "Tôi chọn Neo4j vì hiệu năng",'
        ' "confidence": 0.9}]'
    )
    signals = _parse_signals("note_a", raw)
    assert len(signals) == 1
    assert signals[0].signal_type == "decision"
    assert signals[0].confidence == 0.9


def test_parse_signals_empty_on_no_array():
    signals = _parse_signals("note_a", "không có JSON")
    assert signals == []


def test_parse_signals_filters_invalid_type():
    raw = '[{"signal_type": "invalid_type", "content": "something", "confidence": 0.8}]'
    signals = _parse_signals("note_a", raw)
    assert signals == []


# ── extract_persona_signals ───────────────────────────────────────────────────

def test_extract_signals_skips_draft(tmp_path: Path):
    note = _make_note(tmp_path, "Tôi quyết định dùng X vì Y", status="draft")
    signals = extract_persona_signals(note)
    assert signals == []


def test_extract_signals_calls_llm(tmp_path: Path):
    note = _make_note(tmp_path, "Tôi ưu tiên local-first vì privacy.", status="review")
    mock_response = (
        '[{"signal_type": "value", "content": "local-first privacy", "confidence": 0.85}]'
    )
    with patch("secondbrain.llm.complete", return_value=mock_response):
        signals = extract_persona_signals(note)
    assert len(signals) == 1
    assert signals[0].signal_type == "value"


# ── synthesize_persona ────────────────────────────────────────────────────────

def test_synthesize_profile():
    signals = [
        PersonaSignal("note_a", "decision", "Chọn Neo4j vì graph traversal", 0.9),
        PersonaSignal("note_b", "value", "Local-first over convenience", 0.85),
        PersonaSignal("note_c", "expertise_domain", "AI/ML Systems", 0.95),
    ]
    mock_json = """{
        "expertise_domains": ["AI/ML Systems"],
        "core_values": ["Local-first over convenience"],
        "decision_patterns": ["Graph-based first principles"],
        "anti_patterns": [],
        "reasoning_style": "Từ use case cụ thể, thiết kế ngược.",
        "knowledge_frontiers": ["HyperGraph reasoning"]
    }"""
    with patch("secondbrain.llm.complete", return_value=mock_json):
        profile = synthesize_persona(signals, owner_name="Test User")
    assert profile.owner_name == "Test User"
    assert "AI/ML Systems" in profile.expertise_domains
    assert "Local-first over convenience" in profile.core_values


# ── to_system_prompt ──────────────────────────────────────────────────────────

def test_to_system_prompt_format():
    profile = PersonaProfile(
        owner_name="Alice",
        expertise_domains=["AI/ML", "System Design"],
        core_values=["Local-first", "Idempotency"],
        decision_patterns=["First principles"],
        reasoning_style="Tiếp cận từ use case.",
        knowledge_frontiers=["HyperGraph"],
    )
    prompt = profile.to_system_prompt()
    assert "Alice" in prompt
    assert "AI/ML" in prompt
    assert "Local-first" in prompt


# ── save / load persona ───────────────────────────────────────────────────────

def test_to_markdown_roundtrip(tmp_path: Path):
    profile = PersonaProfile(
        owner_name="Bob",
        expertise_domains=["AI Systems"],
        core_values=["Speed over perfection"],
        decision_patterns=["Prototype first"],
        anti_patterns=["No vendor lock-in"],
        reasoning_style="Bottom-up thinking.",
        knowledge_frontiers=["FSRS"],
        generated_at="2026-05-28",
        source_note_count=10,
    )
    save_persona(profile, tmp_path)
    loaded = load_persona(tmp_path)
    assert loaded is not None
    assert loaded.owner_name == "Bob"
    assert "AI Systems" in loaded.expertise_domains
    assert "Speed over perfection" in loaded.core_values
    assert "Prototype first" in loaded.decision_patterns


def test_load_persona_returns_none_when_no_file(tmp_path: Path):
    result = load_persona(tmp_path)
    assert result is None


# ── build_persona skips draft ─────────────────────────────────────────────────

def test_build_persona_skips_draft(tmp_path: Path):
    """build_persona không extract signals từ note status:draft."""
    draft = tmp_path / "draft.md"
    draft.write_text(
        "---\ncreated: 2026-01-01\ntags: []\nstatus: draft\nconfidence: low\n---\nDraft content",
        encoding="utf-8",
    )

    with patch("secondbrain.persona.extract_persona_signals") as mock_extract:
        mock_extract.return_value = []
        from secondbrain.persona import build_persona

        with patch("secondbrain.persona.synthesize_persona") as mock_synth:
            mock_synth.return_value = PersonaProfile(owner_name="test")
            build_persona(tmp_path, save=False)
        # extract_persona_signals KHÔNG được gọi cho draft note
        # (draft bị filter trước khi gọi extract)
        # Chỉ kiểm tra rằng không có signal nào từ draft
        for call in mock_extract.call_args_list:
            note_arg = call[0][0]
            assert note_arg.meta.get("status") != "draft"
