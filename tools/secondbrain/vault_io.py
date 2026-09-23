"""Đọc & kiểm tra vault Obsidian: parse frontmatter YAML + body, validate schema.

Đây là nền tảng mọi pipeline phía sau dùng (tagging, linking, extract...).
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import frontmatter
import yaml

# Schema chuẩn (xem CLAUDE.md mục Quy ước)
REQUIRED_FIELDS = ("created", "tags", "status", "confidence")
VALID_STATUS = {"draft", "review", "evergreen"}
VALID_CONFIDENCE = {"low", "medium", "high"}
VALID_IMPORTANCE = {"low", "medium", "high", "critical"}  # Phase 9A optional field

# Thư mục không coi là "note nội dung" (raw/PARA). _Wiki có lint schema riêng (wiki.py).
# Loại cả thư mục CONFIG ẩn (.agents=AGENTS.md cho Codex/GitNexus, .claude=settings, .smart-env=
# cache plugin) — chúng KHÔNG phải note, validate không nên đòi frontmatter schema ở đó.
IGNORED_DIRS = {
    "_Templates", "_Meta", "_Wiki", ".obsidian", ".trash", ".agents", ".claude", ".smart-env",
}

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


class _FastYAMLHandler(frontmatter.default_handlers.YAMLHandler):
    """Parse frontmatter bằng loader C của libyaml (cùng ngữ nghĩa SafeLoader, nhanh hơn nhiều).

    `python-frontmatter` mặc định dùng `yaml.SafeLoader` thuần Python. Profile `sb wiki search`
    trên vault 454 trang: YAML parse chiếm ~1/4 thời gian mỗi câu query vì mỗi lượt đọc lại
    toàn bộ trang. Máy không có libyaml → tự rơi về SafeLoader cũ.
    """

    _LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

    def load(self, fm: str, **kwargs: object) -> object:
        kwargs.setdefault("Loader", self._LOADER)
        return yaml.load(fm, **kwargs)  # type: ignore[arg-type]


_FAST_YAML = _FastYAMLHandler()


def load_note(path: str | Path) -> Note:
    post = frontmatter.load(str(path), handler=_FAST_YAML)
    return Note(path=Path(path), meta=dict(post.metadata), body=post.content)


def iter_notes(vault: str | Path) -> Iterator[Note]:
    """Duyệt mọi note .md trong vault, bỏ qua thư mục hệ thống/template."""
    for p in sorted(Path(vault).rglob("*.md")):
        if any(part in IGNORED_DIRS for part in p.parts):
            continue
        yield load_note(p)


# Nguồn raw chờ nạp wiki: 00_Inbox (capture/radar/template Second Brain) + Clippings (thư mục
# MẶC ĐỊNH của Obsidian Web Clipper — clip bằng template gốc vẫn được nạp, không cần chuyển tay).
INBOX_DIRS = ("00_Inbox", "Clippings")
# Template gốc Web Clipper chỉ ghi title/source/author/published/created/description/tags —
# không có status/confidence của schema này. Clip vẫn hợp lệ nếu có created + source.
CLIP_REQUIRED_FIELDS = ("created", "source")


def inbox_files(vault: str | Path) -> list[Path]:
    """Mọi note raw ở thư mục inbox (`INBOX_DIRS`), sắp theo đường dẫn."""
    return sorted(f for d in INBOX_DIRS for f in (Path(vault) / d).glob("*.md"))


def is_web_clip(note: Note) -> bool:
    """Note do Obsidian Web Clipper tạo: tag `clippings` (template gốc + template Second Brain)
    hoặc nằm trong thư mục `Clippings/`."""
    tags = note.meta.get("tags") or []
    tags = [tags] if isinstance(tags, str) else tags
    return "Clippings" in note.path.parent.parts or "clippings" in {str(t).strip() for t in tags}


def validate_frontmatter(note: Note) -> list[str]:
    """Trả về danh sách lỗi schema (rỗng nghĩa là hợp lệ)."""
    issues: list[str] = []
    for f in CLIP_REQUIRED_FIELDS if is_web_clip(note) else REQUIRED_FIELDS:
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


def save_note(note: Note, path: str | Path = None) -> None:
    """Lưu note vào file (cập nhật frontmatter + body).

    Giữ THỨ TỰ field như trong `meta` và đặt `type:` lên dòng đầu (quy ước _SCHEMA) — YAML dump
    mặc định sort key sẽ xáo mọi note mỗi lần ghi.
    """
    path = Path(path or note.path)
    path.parent.mkdir(parents=True, exist_ok=True)

    meta = {"type": note.meta["type"], **note.meta} if "type" in note.meta else note.meta
    post = frontmatter.Post(note.body, **meta)
    with open(path, "w", encoding="utf-8") as f:
        f.write(frontmatter.dumps(post, sort_keys=False))

    # Cập nhật path của note nếu đã move
    note.path = path


_FM_BLOCK = re.compile(r"---\n.*?\n---\n", re.S)


def read_body(path: str | Path) -> str:
    """THÂN note nguyên văn (không qua python-frontmatter — nó cắt khoảng trắng đầu/cuối)."""
    text = Path(path).read_text(encoding="utf-8")
    m = _FM_BLOCK.match(text)
    return text[m.end():] if m else text


def write_body(path: str | Path, body: str) -> None:
    """Thay THÂN note, giữ NGUYÊN VĂN khối frontmatter (khác `save_note`: dump lại cả YAML)."""
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    m = _FM_BLOCK.match(text)
    p.write_text((text[:m.end()] if m else "") + body, encoding="utf-8")


def patch_frontmatter(path: str | Path, fields: dict[str, Any]) -> None:
    """Đặt field frontmatter TẠI CHỖ — giữ thứ tự/định dạng các dòng khác + body nguyên vẹn.

    Khác `save_note` (dump lại cả YAML → sort key, đẩy `type:` khỏi dòng đầu, đổi style list).
    Field đã có (kể cả giá trị nhiều dòng) được thay; chưa có → thêm cuối frontmatter.
    Giá trị ghi dạng JSON — tập con hợp lệ của YAML.
    """
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError(f"không có frontmatter: {p}")
    fm = m.group(1)
    for key, value in fields.items():
        line = f"{key}: {json.dumps(value, ensure_ascii=False)}"
        # key + dòng tiếp nối (thụt lề HOẶC mục '- x' sát lề — kiểu save_note ghi) → thay cả khối
        pat = rf"^{re.escape(key)}:.*(?:\n(?:[ \t]|- ).*)*"
        fm, n = re.subn(pat, lambda _m, ln=line: ln, fm, count=1, flags=re.M)
        if not n:
            fm += "\n" + line
    p.write_text(text[:m.start(1)] + fm + text[m.end(1):], encoding="utf-8")
