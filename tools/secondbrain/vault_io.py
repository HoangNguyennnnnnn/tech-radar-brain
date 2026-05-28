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

# Thư mục không coi là "note nội dung"
IGNORED_DIRS = {"_Templates", "_Meta", ".obsidian", ".trash"}

_WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)")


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

    return issues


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
