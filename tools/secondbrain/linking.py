"""Gợi ý liên kết giữa các note qua cosine similarity (embedding local).

Link "mạnh" (strong): cosine ≥ SB_STRONG_LINK_THRESHOLD — cùng concept.
Link "yếu"  (weak)  : cosine ≥ SB_COSINE_THRESHOLD      — cùng domain.

Vector cache theo hash nội dung (`embeddings.embed_cached`, file .linkcache.json riêng) → chỉ
embed note mới/đổi, không quét lại toàn vault mỗi lần.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .vault_io import Note, iter_notes


@dataclass
class LinkResult:
    note: Note
    similarity: float
    strength: str  # "strong" | "weak"


def find_related(note: Note, vault: Path) -> list[LinkResult]:
    """Tìm các note liên quan trong vault bằng cosine similarity."""
    from . import embeddings
    from .config import get_settings

    s = get_settings()
    all_notes = [n for n in iter_notes(vault) if n.path != note.path]
    if not all_notes:
        return []

    # Cache hash RIÊNG cho link (note raw). KHÔNG dùng chung file với wiki search:
    # hai tập text rời nhau (link=note raw, search=trang _Wiki) → chung file sẽ prune
    # đè nhau mỗi lần gọi → thrash, mất sạch tác dụng cache. Tách file là hết.
    cache = Path(vault) / "_Wiki" / "_meta" / ".linkcache.json"
    texts = [_note_text(n) for n in [note, *all_notes]]
    vecs = embeddings.embed_cached(texts, cache)
    target_vec, *candidate_vecs = vecs

    results: list[LinkResult] = []
    for candidate, vec in zip(all_notes, candidate_vecs, strict=False):
        sim = embeddings.cosine(target_vec, vec)
        if sim >= s.cosine_threshold:
            strength = "strong" if sim >= s.strong_link_threshold else "weak"
            results.append(LinkResult(note=candidate, similarity=round(sim, 4), strength=strength))

    return sorted(results, key=lambda r: r.similarity, reverse=True)


def _note_text(note: Note) -> str:
    """Văn bản đại diện cho note khi embed (tiêu đề + 500 ký tự body đầu)."""
    return f"{note.title}\n{note.body[:500]}"
