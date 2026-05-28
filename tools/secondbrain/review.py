"""Phase 5 — Spaced repetition: liệt kê note đến hạn ôn tập.

Interval theo `confidence` (cao = chu kỳ dài hơn, kiểu Anki/SM-2-lite):
  low → 7 ngày, medium → 21 ngày, high → 60 ngày.
Đến hạn khi: today − last_reviewed (fallback `created`) ≥ interval.

Phase 10A — FSRS (Free Spaced Repetition Scheduler):
  FSRS formula: R = e^(-t/S), target R = 0.9
  next_review = round(-S * ln(0.9))   # ≈ S * 0.105
  S (stability): tăng sau review thành công, giảm khi quên
  D (difficulty): 0.1 – 1.0 (mặc định 0.5)
  YAML fields: fsrs_stability (float), fsrs_difficulty (float)
  Backward compat: nếu không có FSRS fields → dùng fixed intervals như cũ.

Đọc field `last_reviewed`/`created` từ YAML; `--apply` cập nhật last_reviewed.
"""

from __future__ import annotations

import math
import os
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

from .vault_io import Note, iter_notes

DEFAULT_INTERVALS = {"low": 7, "medium": 21, "high": 60}
_FSRS_TARGET_RETENTION = 0.9


def fsrs_next_review(stability: float, difficulty: float = 0.5) -> int:
    """Tính số ngày đến lần review tiếp theo theo FSRS.

    Formula: next = round(-S * ln(R_target))
    Với S = stability, R_target = 0.9 → multiplier ≈ 0.105
    """
    stability = max(0.1, stability)
    difficulty = max(0.1, min(1.0, difficulty))
    return max(1, round(-stability * math.log(_FSRS_TARGET_RETENTION)))


def update_fsrs_stability(
    prev_stability: float,
    difficulty: float,
    retrieved: bool,
) -> float:
    """Cập nhật stability sau một lần review.

    Args:
        prev_stability: S trước review
        difficulty: D của note (0.1-1.0)
        retrieved: True nếu nhớ được (review thành công), False nếu quên

    Returns:
        S mới
    """
    prev_stability = max(0.1, prev_stability)
    difficulty = max(0.1, min(1.0, difficulty))
    if retrieved:
        # Stability tăng: phụ thuộc vào độ khó
        return round(prev_stability * (1.0 + 0.9 / difficulty), 3)
    else:
        # Stability giảm sau khi quên
        return round(max(1.0, prev_stability * 0.5), 3)


@dataclass
class DueNote:
    note: Note
    days_overdue: int     # 0 = vừa đến hạn hôm nay; >0 = quá hạn
    interval_days: int    # chu kỳ áp dụng
    last_reviewed: date | None  # None nếu chưa từng review
    use_fsrs: bool = False       # True nếu note có FSRS fields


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
    """Note đến hạn ôn (today − baseline ≥ interval). Sort: quá hạn nhiều nhất trước.

    Phase 10A: ưu tiên FSRS nếu note có `fsrs_stability`. Fallback sang fixed interval.
    """
    today = today or date.today()
    intervals = _intervals()
    due: list[DueNote] = []

    for n in notes:
        last = _parse_date(n.meta.get("last_reviewed")) or _parse_date(n.meta.get("created"))
        if last is None:
            continue

        age = (today - last).days

        # FSRS mode: dùng nếu note có fsrs_stability
        fsrs_stability = n.meta.get("fsrs_stability")
        if fsrs_stability is not None:
            try:
                stability = float(fsrs_stability)
                difficulty = float(n.meta.get("fsrs_difficulty", 0.5))
                interval = fsrs_next_review(stability, difficulty)
                if age >= interval:
                    due.append(DueNote(n, age - interval, interval, last, use_fsrs=True))
                continue
            except (TypeError, ValueError):
                pass  # fallback sang fixed interval

        # Fixed interval mode (backward compat)
        conf = str(n.meta.get("confidence") or "medium").lower()
        interval = intervals.get(conf, intervals["medium"])
        if age >= interval:
            due.append(DueNote(n, age - interval, interval, last, use_fsrs=False))

    due.sort(key=lambda d: -d.days_overdue)
    return due


def mark_reviewed(
    note: Note,
    today: date | None = None,
    retrieved: bool = True,
) -> None:
    """Ghi last_reviewed=today vào frontmatter (in-place trên disk).

    Phase 10A: nếu note có FSRS fields, cập nhật fsrs_stability theo kết quả.
    """
    import frontmatter as fm

    today = today or date.today()
    post = fm.load(str(note.path))
    post["last_reviewed"] = today.isoformat()

    # FSRS update: nếu note có fsrs_stability
    if "fsrs_stability" in post.metadata:
        try:
            prev_s = float(post.metadata["fsrs_stability"])
            diff = float(post.metadata.get("fsrs_difficulty", 0.5))
            post["fsrs_stability"] = update_fsrs_stability(prev_s, diff, retrieved)
        except (TypeError, ValueError):
            pass

    note.path.write_text(fm.dumps(post), encoding="utf-8")


def list_due_in_vault(vault: Path, today: date | None = None) -> list[DueNote]:
    """Helper end-to-end cho CLI: load vault → find_due."""
    return find_due(list(iter_notes(vault)), today)
