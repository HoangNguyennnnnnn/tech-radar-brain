"""Test linking.py — mock embeddings để không download model fastembed."""

from __future__ import annotations

import math
from pathlib import Path
from unittest.mock import patch

from secondbrain import linking, vault_io

NOTE_TEMPLATE = """\
---
created: 2026-05-28
tags: [type/concept, domain/ai]
status: evergreen
confidence: high
last_reviewed: 2026-05-28
---
{body}
"""


def _vec(angle_deg: float) -> list[float]:
    """Vector 4 chiều với hướng cho trước — dễ kiểm soát cosine."""
    r = math.radians(angle_deg)
    base = [math.cos(r), math.sin(r), 0.0, 0.0]
    norm = math.sqrt(sum(x * x for x in base))
    return [x / norm for x in base]


def _write(p: Path, body: str) -> Path:
    p.write_text(NOTE_TEMPLATE.format(body=body), encoding="utf-8")
    return p


def test_find_related_strong_and_weak(tmp_path: Path):
    # Đặt tên files theo alphabet để iter_notes trả về thứ tự cố định: close, far, medium, target
    (tmp_path / "_Atomic").mkdir()
    _write(tmp_path / "_Atomic" / "a_close.md", "Very close concept")   # idx 0 trong all_notes
    _write(tmp_path / "_Atomic" / "b_far.md", "Completely different")   # idx 1
    _write(tmp_path / "_Atomic" / "c_medium.md", "Somewhat related")    # idx 2
    target_p = _write(tmp_path / "_Atomic" / "d_target.md", "Target concept")  # idx 3 (excluded)

    # embed([target, close, far, medium]) → vecs theo thứ tự [note, *all_notes]
    # all_notes = [close, far, medium] (target bị lọc ra), nên batch là [target, close, far, medium]
    # strong: cos(2°)≈0.9994 ≥ 0.85 | weak: cos(40°)≈0.766 ∈ [0.75,0.85) | far: cos(90°)=0 < 0.75
    mock_vecs = [_vec(0), _vec(2), _vec(90), _vec(40)]

    with patch("secondbrain.embeddings.embed", return_value=mock_vecs):
        target = vault_io.load_note(target_p)
        results = linking.find_related(target, tmp_path)

    titles = [r.note.title for r in results]
    assert "a_close" in titles
    assert "c_medium" in titles
    assert "b_far" not in titles

    by_title = {r.note.title: r for r in results}
    assert by_title["a_close"].strength == "strong"
    assert by_title["c_medium"].strength == "weak"
    assert results[0].similarity >= results[-1].similarity


def test_find_related_empty_vault(tmp_path: Path):
    target_p = _write(tmp_path / "only.md", "Only note")
    mock_vecs = [_vec(0)]
    with patch("secondbrain.embeddings.embed", return_value=mock_vecs):
        target = vault_io.load_note(target_p)
        results = linking.find_related(target, tmp_path)
    assert results == []
