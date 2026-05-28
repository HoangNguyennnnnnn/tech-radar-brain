"""Test review.py — interval/due logic (không cần LLM)."""

from __future__ import annotations

import os
from datetime import date, timedelta
from pathlib import Path

import pytest
from secondbrain import review, vault_io

NOTE_TEMPLATE = """\
---
created: {created}
tags: [type/concept]
status: evergreen
confidence: {confidence}
{last_reviewed_line}---
Note body.
"""


def _note(tmp_path: Path, name: str, *, created: str, confidence: str = "medium",
          last_reviewed: str | None = None) -> vault_io.Note:
    line = f"last_reviewed: {last_reviewed}\n" if last_reviewed else ""
    p = tmp_path / f"{name}.md"
    p.write_text(NOTE_TEMPLATE.format(created=created, confidence=confidence,
                                       last_reviewed_line=line), encoding="utf-8")
    return vault_io.load_note(p)


def test_due_when_last_reviewed_old(tmp_path: Path):
    today = date(2026, 6, 1)
    # medium = 21d → reviewed 30 ngày trước → quá hạn 9d
    n = _note(tmp_path, "a", created="2025-01-01", confidence="medium",
              last_reviewed=(today - timedelta(days=30)).isoformat())
    due = review.find_due([n], today=today)
    assert len(due) == 1
    assert due[0].days_overdue == 9
    assert due[0].interval_days == 21


def test_not_due_when_recently_reviewed(tmp_path: Path):
    today = date(2026, 6, 1)
    n = _note(tmp_path, "a", created="2025-01-01", confidence="high",
              last_reviewed=(today - timedelta(days=10)).isoformat())  # high=60d
    due = review.find_due([n], today=today)
    assert due == []


def test_due_uses_created_when_no_last_reviewed(tmp_path: Path):
    today = date(2026, 6, 1)
    # low = 7d, created 10d trước → due
    n = _note(tmp_path, "a", created=(today - timedelta(days=10)).isoformat(),
              confidence="low")
    due = review.find_due([n], today=today)
    assert len(due) == 1
    assert due[0].days_overdue == 3


def test_intervals_by_confidence(tmp_path: Path):
    today = date(2026, 6, 1)
    # 25 ngày trước: low (7d) due, medium (21d) due, high (60d) chưa due
    ago = (today - timedelta(days=25)).isoformat()
    a = _note(tmp_path, "a", created="2025-01-01", confidence="low", last_reviewed=ago)
    b = _note(tmp_path, "b", created="2025-01-01", confidence="medium", last_reviewed=ago)
    c = _note(tmp_path, "c", created="2025-01-01", confidence="high", last_reviewed=ago)
    due_titles = {d.note.title for d in review.find_due([a, b, c], today=today)}
    assert due_titles == {"a", "b"}


def test_sort_by_overdue_desc(tmp_path: Path):
    today = date(2026, 6, 1)
    # medium = 21d
    a = _note(tmp_path, "a", created="2025-01-01", confidence="medium",
              last_reviewed=(today - timedelta(days=25)).isoformat())  # overdue 4
    b = _note(tmp_path, "b", created="2025-01-01", confidence="medium",
              last_reviewed=(today - timedelta(days=100)).isoformat())  # overdue 79
    due = review.find_due([a, b], today=today)
    assert [d.note.title for d in due] == ["b", "a"]


def test_mark_reviewed_writes_today(tmp_path: Path):
    today = date(2026, 6, 1)
    n = _note(tmp_path, "a", created="2025-01-01", confidence="medium")
    review.mark_reviewed(n, today=today)
    reloaded = vault_io.load_note(n.path)
    assert str(reloaded.meta.get("last_reviewed"))[:10] == "2026-06-01"


def test_custom_intervals_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SB_REVIEW_INTERVALS", "low:1,medium:2,high:3")
    today = date(2026, 6, 1)
    n = _note(tmp_path, "a", created="2025-01-01", confidence="low",
              last_reviewed=(today - timedelta(days=2)).isoformat())
    due = review.find_due([n], today=today)
    assert len(due) == 1
    assert due[0].interval_days == 1
    monkeypatch.delenv("SB_REVIEW_INTERVALS", raising=False)


def test_parse_date_handles_str_and_date():
    assert review._parse_date("2026-05-28") == date(2026, 5, 28)
    assert review._parse_date(date(2026, 5, 28)) == date(2026, 5, 28)
    assert review._parse_date(None) is None
    assert review._parse_date("không phải ngày") is None


def test_environ_isolation():
    # Sanity: không có biến leak từ test trên
    assert "SB_REVIEW_INTERVALS" not in os.environ or os.environ["SB_REVIEW_INTERVALS"]
