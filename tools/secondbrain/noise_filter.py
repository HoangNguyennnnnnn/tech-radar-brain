"""Phase 12 — Selective Memory Gate (Noise Filter).

Dual-layer pipeline theo MemORAI 2026:
  Lớp 1: Memory gate — LLM phân loại từng chunk (personal_signal / boilerplate / noise)
  Lớp 2: Noise summary — tóm tắt phần bị lọc để không mất context hoàn toàn

Tích hợp vào extract.py khi SB_NOISE_FILTER_ENABLED=true: filter trước khi gọi LLM extract triple.
"""

from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from .vault_io import Chunk, Note

logger = logging.getLogger("secondbrain.noise_filter")

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


class ChunkRelevance(str, Enum):
    PERSONAL_SIGNAL = "personal_signal"
    KNOWLEDGE_REF = "knowledge_ref"
    BOILERPLATE = "boilerplate"
    NOISE = "noise"


@dataclass
class ChunkFilterResult:
    chunk_id: str
    relevance: ChunkRelevance
    confidence: float          # 0.0–1.0
    reason: str
    noise_summary: str | None = None


@dataclass
class FilterReport:
    total: int = 0
    kept: int = 0
    dropped: int = 0
    drop_rate: float = 0.0
    noise_summaries: dict[str, str] = field(default_factory=dict)  # note_title → summary

    def __post_init__(self) -> None:
        if self.total > 0:
            self.drop_rate = round(self.dropped / self.total, 3)


def classify_chunk(chunk_text: str) -> ChunkFilterResult:
    """LLM phân loại 1 chunk. Trả về ChunkFilterResult với relevance + confidence."""
    from . import llm

    template = (_PROMPTS_DIR / "memory_gate.txt").read_text(encoding="utf-8")
    raw = llm.complete(template.format(chunk=chunk_text[:1000]))
    return _parse_classification(chunk_text[:40], raw)


def _parse_classification(chunk_id: str, raw: str) -> ChunkFilterResult:
    """Parse JSON từ LLM response."""
    match = re.search(r"\{[^{}]+\}", raw, re.DOTALL)
    if not match:
        # Fallback: assume personal_signal với low confidence
        return ChunkFilterResult(
            chunk_id=chunk_id,
            relevance=ChunkRelevance.PERSONAL_SIGNAL,
            confidence=0.5,
            reason="parse error — default keep",
        )
    try:
        data = json.loads(match.group())
        relevance_str = str(data.get("relevance", "personal_signal")).lower()
        try:
            relevance = ChunkRelevance(relevance_str)
        except ValueError:
            relevance = ChunkRelevance.PERSONAL_SIGNAL
        return ChunkFilterResult(
            chunk_id=chunk_id,
            relevance=relevance,
            confidence=float(data.get("confidence", 0.5)),
            reason=str(data.get("reason", "")),
        )
    except (json.JSONDecodeError, TypeError, ValueError):
        return ChunkFilterResult(
            chunk_id=chunk_id,
            relevance=ChunkRelevance.PERSONAL_SIGNAL,
            confidence=0.5,
            reason="parse error — default keep",
        )


def _summarize_dropped(dropped_chunks: list[Chunk]) -> str:
    """LLM tóm tắt nội dung bị lọc (lớp 2). Trả về empty string nếu không có gì."""
    if not dropped_chunks:
        return ""
    from . import llm

    combined = "\n---\n".join(c.body[:300] for c in dropped_chunks)
    template = (_PROMPTS_DIR / "noise_summary.txt").read_text(encoding="utf-8")
    return llm.complete(template.format(dropped_chunks=combined)).strip()


def filter_note_chunks(
    note: Note,
    chunks: list[Chunk],
    threshold: float | None = None,
    keep_knowledge_ref: bool | None = None,
) -> tuple[list[Chunk], str]:
    """Dual-layer filter: classify chunks → lọc → tóm tắt phần dropped.

    Args:
        note: Note gốc (dùng để log)
        chunks: Danh sách Chunk từ vault_io.extract_chunks()
        threshold: Confidence threshold (mặc định từ config SB_NOISE_THRESHOLD)
        keep_knowledge_ref: Giữ knowledge_ref không? (mặc định từ SB_NOISE_KNOWLEDGE_REF)

    Returns:
        (kept_chunks, noise_summary)
    """
    from .config import get_settings

    s = get_settings()
    threshold = threshold if threshold is not None else s.noise_threshold
    keep_ref = keep_knowledge_ref if keep_knowledge_ref is not None else s.noise_keep_knowledge_ref

    if not chunks:
        return [], ""

    kept: list[Chunk] = []
    dropped: list[Chunk] = []

    for chunk in chunks:
        try:
            result = classify_chunk(chunk.body)
        except Exception as e:
            logger.warning(f"classify_chunk failed for {chunk.id}: {e} — keeping chunk")
            kept.append(chunk)
            continue

        should_keep = (
            result.confidence >= threshold
            and result.relevance in (
                ChunkRelevance.PERSONAL_SIGNAL,
                *([] if not keep_ref else [ChunkRelevance.KNOWLEDGE_REF]),
            )
        )
        if should_keep:
            kept.append(chunk)
        else:
            dropped.append(chunk)
            logger.debug(f"Dropped chunk [{result.relevance}|{result.confidence:.2f}]: {chunk.id}")

    noise_summary = ""
    if dropped:
        try:
            noise_summary = _summarize_dropped(dropped)
        except Exception as e:
            logger.warning(f"noise summary failed for {note.title}: {e}")

    logger.info(
        f"filter_note_chunks: {note.title} — kept {len(kept)}/{len(chunks)} chunks"
    )
    return kept, noise_summary


def filter_vault(
    vault: Path,
    folder: str | None = None,
    dry_run: bool = True,
) -> FilterReport:
    """Quét vault (hoặc folder), filter từng note, trả về FilterReport.

    dry_run=True: chỉ đếm, không ghi noise_summary vào frontmatter.
    dry_run=False: ghi `noise_summary` vào YAML frontmatter của note đã filter.
    Idempotent: chạy lại trên note không đổi → kết quả giống nhau.
    """
    from . import vault_io

    target = vault / folder if folder else vault
    notes = list(vault_io.iter_notes(target))

    report = FilterReport(total=0, kept=0, dropped=0)

    for note in notes:
        chunks = vault_io.extract_chunks(note)
        if not chunks:
            continue

        report.total += len(chunks)
        try:
            kept, noise_summary = filter_note_chunks(note, chunks)
        except Exception as e:
            logger.warning(f"filter_vault error on {note.title}: {e}")
            report.kept += len(chunks)
            continue

        report.kept += len(kept)
        report.dropped += len(chunks) - len(kept)

        if noise_summary:
            report.noise_summaries[note.title] = noise_summary
            if not dry_run:
                _write_noise_summary(note, noise_summary)

    report.drop_rate = round(report.dropped / report.total, 3) if report.total > 0 else 0.0
    return report


def _write_noise_summary(note: Note, summary: str) -> None:
    """Ghi noise_summary vào YAML frontmatter của note (idempotent)."""
    import frontmatter as fm

    try:
        post = fm.load(str(note.path))
        post["noise_summary"] = summary
        note.path.write_text(fm.dumps(post), encoding="utf-8")
    except Exception as e:
        logger.warning(f"_write_noise_summary failed for {note.title}: {e}")


def filter_report_to_text(report: FilterReport) -> str:
    """Chuyển FilterReport thành text hiển thị trên CLI."""
    lines = [
        f"Tổng chunk: {report.total}",
        f"Giữ lại  : {report.kept} ({100*(1-report.drop_rate):.1f}%)",
        f"Bỏ qua   : {report.dropped} ({100*report.drop_rate:.1f}%)",
    ]
    if report.noise_summaries:
        lines.append(f"\nNoise summaries ({len(report.noise_summaries)} note):")
        for title, summary in list(report.noise_summaries.items())[:5]:
            lines.append(f"  • {title}: {summary[:80]}")
    return "\n".join(lines)
