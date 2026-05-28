"""Phase 16A — Dynamic Memory Decay (FadeMem-style, Jan 2026).

Mô phỏng quên tự nhiên: mỗi note có `memory_strength` ∈ [0,1] giảm dần theo
thời gian (Ebbinghaus), trừ khi được truy cập / reinforced.

Công thức decay:  v(t) = v₀ · exp(-λ · Δt^β)
  - λ (decay_lambda): tốc độ decay cơ sở
  - β: long_term → 0.8 (sub-linear, quên chậm); short_term → 1.2 (super-linear, quên nhanh)
  - Δt: số ngày kể từ last_accessed (fallback created)

Importance score quyết định tầng:
  I = α·relevance + β·(f/(1+f)) + γ·recency
  (relevance để runtime; ở batch decay dùng access_count + recency là chính)

Pruning:
  strength < decay_archive_threshold → đề xuất archive (04_Archives/)
  strength < decay_prune_threshold   → đề xuất prune khỏi graph (giữ raw markdown)

Guardrail: mặc định suggest-only. `--apply` mới ghi memory_strength vào frontmatter.
KHÔNG tự move/xoá note (theo guardrail vault = dữ liệu thật của user).
"""

from __future__ import annotations

import logging
import math
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .vault_io import Note, iter_notes

logger = logging.getLogger("secondbrain.decay")


@dataclass
class DecayResult:
    note_title: str
    old_strength: float
    new_strength: float
    layer: str
    days_since_access: int
    action: str  # "keep" | "archive" | "prune"


@dataclass
class DecayReport:
    total: int = 0
    decayed: int = 0
    archive_candidates: list[str] = field(default_factory=list)
    prune_candidates: list[str] = field(default_factory=list)
    results: list[DecayResult] = field(default_factory=list)


def ebbinghaus_strength(
    initial: float,
    elapsed_days: float,
    lam: float,
    beta: float,
) -> float:
    """v(t) = v₀ · exp(-λ · Δt^β). Clamp về [0,1]."""
    if elapsed_days <= 0:
        return min(1.0, max(0.0, initial))
    decay = math.exp(-lam * (elapsed_days ** beta))
    return min(1.0, max(0.0, initial * decay))


def importance_score(
    access_count: int,
    recency_days: float,
    *,
    alpha: float = 0.4,
    beta: float = 0.4,
    gamma: float = 0.2,
    recency_scale: float = 30.0,
) -> float:
    """I = α·base + β·(f/(1+f)) + γ·recency.

    base: 0.5 (không có semantic relevance ở batch mode)
    f/(1+f): saturating access frequency
    recency: exp(-recency_days / scale)
    """
    base = 0.5
    freq_term = access_count / (1 + access_count)
    recency_term = math.exp(-recency_days / recency_scale)
    return alpha * base + beta * freq_term + gamma * recency_term


def assign_layer(importance: float, threshold: float) -> str:
    """importance ≥ threshold → long_term; ngược lại short_term."""
    return "long_term" if importance >= threshold else "short_term"


def _days_since(note: Note, today: date) -> int:
    """Số ngày kể từ last_accessed (fallback last_reviewed → created)."""
    from .review import _parse_date

    base = (
        _parse_date(note.meta.get("last_accessed"))
        or _parse_date(note.meta.get("last_reviewed"))
        or _parse_date(note.meta.get("created"))
    )
    if base is None:
        return 0
    return max(0, (today - base).days)


def compute_decay(note: Note, today: date | None = None) -> DecayResult:
    """Tính memory_strength mới cho 1 note dựa trên decay + importance."""
    from .config import get_settings

    s = get_settings()
    today = today or date.today()
    elapsed = _days_since(note, today)

    imp = importance_score(note.access_count, elapsed)
    layer = assign_layer(imp, s.decay_layer_threshold)
    beta = s.decay_beta_long if layer == "long_term" else s.decay_beta_short

    new_strength = ebbinghaus_strength(note.memory_strength, elapsed, s.decay_lambda, beta)

    if new_strength < s.decay_prune_threshold:
        action = "prune"
    elif new_strength < s.decay_archive_threshold:
        action = "archive"
    else:
        action = "keep"

    return DecayResult(
        note_title=note.title,
        old_strength=round(note.memory_strength, 3),
        new_strength=round(new_strength, 3),
        layer=layer,
        days_since_access=elapsed,
        action=action,
    )


def run_decay(
    vault: Path,
    dry_run: bool = True,
    today: date | None = None,
) -> DecayReport:
    """Quét vault, tính decay từng note. dry_run=True chỉ báo cáo, không ghi.

    `--apply` (dry_run=False): ghi memory_strength + memory_layer vào frontmatter.
    KHÔNG tự move/xoá note — chỉ liệt kê archive/prune candidates.
    """
    today = today or date.today()
    report = DecayReport()

    for note in iter_notes(vault):
        report.total += 1
        result = compute_decay(note, today)
        report.results.append(result)

        if result.new_strength != result.old_strength:
            report.decayed += 1

        if result.action == "archive":
            report.archive_candidates.append(note.title)
        elif result.action == "prune":
            report.prune_candidates.append(note.title)

        if not dry_run:
            _write_memory_fields(note, result, today)

    return report


def _write_memory_fields(note: Note, result: DecayResult, today: date) -> None:
    """Ghi memory_strength + memory_layer vào YAML frontmatter (idempotent)."""
    import frontmatter as fm

    try:
        post = fm.load(str(note.path))
        post["memory_strength"] = result.new_strength
        post["memory_layer"] = result.layer
        note.path.write_text(fm.dumps(post), encoding="utf-8")
    except Exception as e:
        logger.warning(f"_write_memory_fields failed for {note.title}: {e}")


def reinforce(note_path: Path, today: date | None = None) -> None:
    """Khi note được truy cập (read_brain hit): tăng access_count + reset last_accessed.

    Reinforcement: memory_strength được bump nhẹ về 1.0 (giống ôn lại làm nhớ hơn).
    """
    import frontmatter as fm

    today = today or date.today()
    try:
        post = fm.load(str(note_path))
        count = int(post.metadata.get("access_count", 0)) + 1
        post["access_count"] = count
        post["last_accessed"] = today.isoformat()
        # Reinforcement: bump strength (không vượt 1.0)
        try:
            cur = float(post.metadata.get("memory_strength", 1.0))
        except (TypeError, ValueError):
            cur = 1.0
        post["memory_strength"] = round(min(1.0, cur + 0.1), 3)
        note_path.write_text(fm.dumps(post), encoding="utf-8")
    except Exception as e:
        logger.warning(f"reinforce failed for {note_path}: {e}")


def decay_report_to_text(report: DecayReport) -> str:
    """Format DecayReport cho CLI."""
    lines = [
        f"Tổng note: {report.total}",
        f"Đã decay : {report.decayed}",
        f"Archive candidates (strength < ngưỡng): {len(report.archive_candidates)}",
        f"Prune candidates (strength rất thấp)   : {len(report.prune_candidates)}",
    ]
    if report.archive_candidates:
        lines.append("\nĐề xuất archive:")
        for t in report.archive_candidates[:10]:
            lines.append(f"  • {t}")
    if report.prune_candidates:
        lines.append("\nĐề xuất prune khỏi graph:")
        for t in report.prune_candidates[:10]:
            lines.append(f"  • {t}")
    return "\n".join(lines)
