"""Đọc & kiểm tra vault Obsidian: parse frontmatter YAML + body, validate schema.

Đây là nền tảng mọi pipeline phía sau dùng (tagging, linking, extract...).
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import frontmatter

# Schema chuẩn (xem CLAUDE.md mục Quy ước)
REQUIRED_FIELDS = ("created", "tags", "status", "confidence")
VALID_STATUS = {"draft", "review", "evergreen"}
VALID_CONFIDENCE = {"low", "medium", "high"}
VALID_IMPORTANCE = {"low", "medium", "high", "critical"}  # Phase 9A optional field

# Thư mục không coi là "note nội dung" (raw/PARA). _Wiki có lint schema riêng (wiki.py).
IGNORED_DIRS = {"_Templates", "_Meta", "_Wiki", ".obsidian", ".trash"}

_WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)")
_HEADING_RE = re.compile(r"^(#{2,3})\s+(.+)$", re.MULTILINE)


@dataclass
class Note:
    path: Path
    meta: dict[str, Any]
    body: str

    @property
    def title(self) -> str:
        return self.path.stem

    @property
    def tags(self) -> list[str]:
        
        t = self.meta.get("tags") or []
        return [str(x) for x in t] if isinstance(t, (list, tuple)) else [str(t)]

    @property
    def wikilinks(self) -> list[str]:
        """Tên các note được [[liên kết]] trong body."""
        return [m.strip() for m in _WIKILINK_RE.findall(self.body)]

    @property
    def importance(self) -> str:
        """Optional importance level (Phase 9A). Mặc định 'medium' nếu không có."""
        return str(self.meta.get("importance", "medium"))

    @property
    def memory_strength(self) -> float:
        """Phase 16A — độ "mạnh" của memory [0.0–1.0]. Mặc định 1.0 (mới tạo)."""
        try:
            return float(self.meta.get("memory_strength", 1.0))
        except (TypeError, ValueError):
            return 1.0

    @property
    def memory_layer(self) -> str:
        """Phase 16A — tầng memory: long_term | short_term. Mặc định long_term."""
        return str(self.meta.get("memory_layer", "long_term"))

    @property
    def access_count(self) -> int:
        """Phase 16A — tổng số lần note được truy cập qua read_brain."""
        try:
            return int(self.meta.get("access_count", 0))
        except (TypeError, ValueError):
            return 0


@dataclass
class Chunk:
    """Sub-note unit: một section H2/H3 trong note (Phase 9A — NodeRAG chunk nodes)."""
    id: str          # "{note_title}::{heading}" — unique key
    heading: str     # Text của heading
    body: str        # Nội dung section
    note_title: str  # Note parent
    note_path: str   # Path của note gốc


def load_note(path: str | Path) -> Note:
    post = frontmatter.load(str(path))
    return Note(path=Path(path), meta=dict(post.metadata), body=post.content)


def iter_notes(vault: str | Path) -> Iterator[Note]:
    """Duyệt mọi note .md trong vault, bỏ qua thư mục hệ thống/template."""
    for p in sorted(Path(vault).rglob("*.md")):
        if any(part in IGNORED_DIRS for part in p.parts):
            continue
        yield load_note(p)


def validate_frontmatter(note: Note) -> list[str]:
    """Trả về danh sách lỗi schema (rỗng nghĩa là hợp lệ)."""
    issues: list[str] = []
    for f in REQUIRED_FIELDS:
        value = note.meta.get(f)
        if value in (None, "", []):
            issues.append(f"thiếu field bắt buộc: {f}")

    status = note.meta.get("status")
    if status is not None and status not in VALID_STATUS:
        issues.append(f"status không hợp lệ: {status!r} (cho phép {sorted(VALID_STATUS)})")

    conf = note.meta.get("confidence")
    if conf is not None and conf not in VALID_CONFIDENCE:
        issues.append(f"confidence không hợp lệ: {conf!r} (cho phép {sorted(VALID_CONFIDENCE)})")

    imp = note.meta.get("importance")
    if imp is not None and imp not in VALID_IMPORTANCE:
        issues.append(f"importance không hợp lệ: {imp!r} (cho phép {sorted(VALID_IMPORTANCE)})")

    return issues


def extract_chunks(note: Note) -> list[Chunk]:
    """Split note body theo H2/H3 headings → list[Chunk].

    Dùng cho NodeRAG chunk-level retrieval (Phase 9A).
    Note không có heading → 1 chunk duy nhất với toàn bộ body.
    """
    chunks: list[Chunk] = []
    matches = list(_HEADING_RE.finditer(note.body))

    if not matches:
        if note.body.strip():
            chunks.append(Chunk(
                id=f"{note.title}::__body__",
                heading="",
                body=note.body.strip(),
                note_title=note.title,
                note_path=str(note.path),
            ))
        return chunks

    for i, m in enumerate(matches):
        heading_text = m.group(2).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(note.body)
        body = note.body[start:end].strip()
        if body:
            chunks.append(Chunk(
                id=f"{note.title}::{heading_text}",
                heading=heading_text,
                body=body,
                note_title=note.title,
                note_path=str(note.path),
            ))

    return chunks


def save_note(note: Note, path: str | Path = None) -> None:
    """Lưu note vào file (cập nhật frontmatter + body)."""
    path = Path(path or note.path)
    path.parent.mkdir(parents=True, exist_ok=True)

    post = frontmatter.Post(note.body, **note.meta)
    with open(path, "w", encoding="utf-8") as f:
        f.write(frontmatter.dumps(post))

    # Cập nhật path của note nếu đã move
    note.path = path


def delete_note(path: str | Path) -> None:
    """Xoá file note."""
    Path(path).unlink(missing_ok=True)
