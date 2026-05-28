"""Test Phase 8 — Insight Decision Records."""

from __future__ import annotations

from unittest.mock import patch

from secondbrain.insight import (
    ContradictionPair,
    generate_decision_records,
    save_decision_records,
)


def test_generate_decision_records_empty():
    """generate_decision_records with empty list returns empty dict."""
    records = generate_decision_records([])
    assert records == {}


def test_generate_decision_records_single_pair(monkeypatch):
    """generate_decision_records calls LLM for each pair."""
    pair = ContradictionPair(
        src="Idea A",
        tgt="Idea B",
        rationale="oppose",
    )

    def mock_complete(prompt):
        if "Idea A" in prompt and "Idea B" in prompt:
            return "These appear contradictory because..."
        return ""

    monkeypatch.setenv("SB_LLM_MODEL", "test-model")

    with patch("secondbrain.llm.complete", side_effect=mock_complete):
        records = generate_decision_records([pair])

    assert "Idea A → Idea B" in records
    assert "contradictory" in records["Idea A → Idea B"]


def test_save_decision_records(tmp_path):
    """save_decision_records creates markdown file with frontmatter."""
    vault = tmp_path / "vault"
    vault.mkdir()

    records = {
        "A → B": "Explanation for A-B contradiction",
    }

    out = save_decision_records(records, "2026-W22", vault)

    assert out.exists()
    assert out.name == "Decisions_2026-W22.md"
    content = out.read_text(encoding="utf-8")
    assert "---" in content
    assert "created:" in content
    assert "tags: [type/decision]" in content
    assert "A → B" in content
    assert "Explanation" in content


def test_save_decision_records_multiple(tmp_path):
    """save_decision_records handles multiple decision records."""
    vault = tmp_path / "vault"
    vault.mkdir()

    records = {
        "X → Y": "First contradiction",
        "M → N": "Second contradiction",
    }

    out = save_decision_records(records, "2026-W22", vault)

    content = out.read_text(encoding="utf-8")
    assert "X → Y" in content
    assert "M → N" in content
