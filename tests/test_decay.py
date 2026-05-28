"""Tests cho decay.py (Phase 16A — Dynamic Memory Decay)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from secondbrain.decay import (
    DecayReport,
    assign_layer,
    compute_decay,
    decay_report_to_text,
    ebbinghaus_strength,
    importance_score,
    reinforce,
    run_decay,
)
from secondbrain.vault_io import Note


def _make_note(tmp_path: Path, name: str, meta_extra: dict | None = None) -> Note:
    p = tmp_path / f"{name}.md"
    meta = {"created": "2026-01-01", "status": "evergreen", "confidence": "medium"}
    if meta_extra:
        meta.update(meta_extra)
    fm_lines = "\n".join(f"{k}: {v}" for k, v in meta.items())
    p.write_text(f"---\n{fm_lines}\n---\nBody content", encoding="utf-8")
    return Note(path=p, meta=meta, body="Body content")


# ── ebbinghaus_strength ───────────────────────────────────────────────────────

def test_ebbinghaus_no_elapsed_returns_initial():
    assert ebbinghaus_strength(0.8, 0, 0.05, 0.8) == 0.8


def test_ebbinghaus_decays_over_time():
    fresh = ebbinghaus_strength(1.0, 1, 0.05, 1.0)
    old = ebbinghaus_strength(1.0, 100, 0.05, 1.0)
    assert old < fresh < 1.0


def test_ebbinghaus_clamps_to_unit_range():
    assert 0.0 <= ebbinghaus_strength(1.0, 10000, 0.5, 1.2) <= 1.0


def test_short_term_decays_faster_than_long_term():
    # cùng elapsed, beta cao hơn (short_term) → strength thấp hơn
    long_term = ebbinghaus_strength(1.0, 30, 0.05, 0.8)
    short_term = ebbinghaus_strength(1.0, 30, 0.05, 1.2)
    assert short_term < long_term


# ── importance_score / assign_layer ────────────────────────────────────────────

def test_importance_higher_with_more_access():
    low = importance_score(access_count=0, recency_days=10)
    high = importance_score(access_count=20, recency_days=10)
    assert high > low


def test_assign_layer_threshold():
    assert assign_layer(0.6, threshold=0.5) == "long_term"
    assert assign_layer(0.4, threshold=0.5) == "short_term"


# ── compute_decay ───────────────────────────────────────────────────────────

def test_compute_decay_fresh_note_keeps(tmp_path: Path):
    note = _make_note(tmp_path, "fresh", {
        "last_accessed": date.today().isoformat(),
        "memory_strength": 1.0,
        "access_count": 5,
    })
    result = compute_decay(note, today=date.today())
    assert result.action == "keep"
    assert result.new_strength >= 0.9


def test_compute_decay_old_note_degrades(tmp_path: Path):
    note = _make_note(tmp_path, "old", {
        "created": "2020-01-01",
        "last_accessed": "2020-01-01",
        "memory_strength": 0.5,
        "access_count": 0,
    })
    result = compute_decay(note, today=date.today())
    # rất cũ → strength giảm mạnh → archive hoặc prune
    assert result.action in ("archive", "prune")
    assert result.new_strength < 0.5


# ── run_decay ───────────────────────────────────────────────────────────────

def test_run_decay_dry_run_does_not_write(tmp_path: Path):
    note = _make_note(tmp_path, "n1", {
        "created": "2020-01-01",
        "last_accessed": "2020-01-01",
        "memory_strength": 0.5,
    })
    original = note.path.read_text(encoding="utf-8")
    report = run_decay(tmp_path, dry_run=True)
    assert isinstance(report, DecayReport)
    assert report.total == 1
    # dry_run → file không đổi
    assert note.path.read_text(encoding="utf-8") == original


def test_run_decay_apply_writes_strength(tmp_path: Path):
    _make_note(tmp_path, "n1", {
        "created": "2020-01-01",
        "last_accessed": "2020-01-01",
        "memory_strength": 0.9,
    })
    run_decay(tmp_path, dry_run=False)
    content = (tmp_path / "n1.md").read_text(encoding="utf-8")
    assert "memory_strength:" in content
    assert "memory_layer:" in content


# ── reinforce ───────────────────────────────────────────────────────────────

def test_reinforce_bumps_access_count(tmp_path: Path):
    note = _make_note(tmp_path, "n1", {"access_count": 3, "memory_strength": 0.5})
    reinforce(note.path)
    content = (tmp_path / "n1.md").read_text(encoding="utf-8")
    assert "access_count: 4" in content
    assert "last_accessed:" in content


def test_reinforce_idempotent_field_count(tmp_path: Path):
    note = _make_note(tmp_path, "n1", {"access_count": 0})
    reinforce(note.path)
    reinforce(note.path)
    content = (tmp_path / "n1.md").read_text(encoding="utf-8")
    # access_count chỉ xuất hiện 1 lần (update, không duplicate)
    assert content.count("access_count:") == 1
    assert "access_count: 2" in content


# ── decay_report_to_text ──────────────────────────────────────────────────────

def test_decay_report_text():
    report = DecayReport(total=5, decayed=3, archive_candidates=["A"], prune_candidates=["B"])
    text = decay_report_to_text(report)
    assert "5" in text
    assert "A" in text
    assert "B" in text
