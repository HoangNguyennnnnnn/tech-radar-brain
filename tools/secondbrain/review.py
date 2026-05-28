"""Phase 5 — Spaced repetition: liệt kê note đến hạn ôn tập.

Interval theo `confidence` (cao = chu kỳ dài hơn, kiểu Anki/SM-2-lite):
  low → 7 ngày, medium → 21 ngày, high → 60 ngày.
Đến hạn khi: today − last_reviewed (fallback `created`) ≥ interval.

Đọc field `last_reviewed`/`created` từ YAML; `--apply` cập nhật last_reviewed.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

from .vault_io import Note, iter_notes

DEFAULT_INTERVALS = {"low": 7, "medium": 21, "high": 60}


@dataclass
class DueNote:
    note: Note
    days_overdue: int     # 0 = vừa đến hạn hôm nay; >0 = quá hạn
    interval_days: int    # chu kỳ áp dụng
    last_reviewed: date | None  # None nếu chưa từng review


def _intervals() -> dict[str, int]:
    """Đọc interval từ env SB_REVIEW_INTERVALS=low:7,medium:21,high:60 (nếu có)."""
    raw = os.environ.get("SB_REVIEW_INTERVALS", "")
    if not raw:
        return DEFAULT_INTERVALS
    out = dict(DEFAULT_INTERVALS)
    for chunk in raw.split(","):
        if ":" in chunk:
            k, v = chunk.split(":", 1)
            try:
                out[k.strip()] = int(v.strip())
            except ValueError:
                continue
    return out


def _parse_date(value: object) -> date | None:
    """Chấp nhận datetime.date, datetime, hoặc string ISO YYYY-MM-DD."""
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str) and value.strip():
        try:
            return date.fromisoformat(value.strip()[:10])
        except ValueError:
            return None
    return None


def find_due(notes: list[Note], today: date | None = None) -> list[DueNote]:
    """Note đến hạn ôn (today − baseline ≥ interval). Sort: quá hạn nhiều nhất trước."""
    today = today or date.today()
    intervals = _intervals()
    due: list[DueNote] = []

    for n in notes:
        conf = str(n.meta.get("confidence") or "medium").lower()
        interval = intervals.get(conf, intervals["medium"])
        last = _parse_date(n.meta.get("last_reviewed")) or _parse_date(n.meta.get("created"))
        if last is None:
            continue  # không có baseline → bỏ qua (validate riêng)
        age = (today - last).days
        if age >= interval:
            due.append(DueNote(n, age - interval, interval, last))

    due.sort(key=lambda d: -d.days_overdue)
    return due


def mark_reviewed(note: Note, today: date | None = None) -> None:
    """Ghi last_reviewed=today vào frontmatter (in-place trên disk)."""
    import frontmatter as fm

    today = today or date.today()
    post = fm.load(str(note.path))
    post["last_reviewed"] = today.isoformat()
    note.path.write_text(fm.dumps(post), encoding="utf-8")


def list_due_in_vault(vault: Path, today: date | None = None) -> list[DueNote]:
    """Helper end-to-end cho CLI: load vault → find_due."""
    return find_due(list(iter_notes(vault)), today)
