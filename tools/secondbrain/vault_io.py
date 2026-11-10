"""Đọc & kiểm tra vault Obsidian: parse frontmatter YAML + body, validate schema.

Đây là nền tảng mọi pipeline phía sau dùng (tagging, linking, extract...).
"""

from __future__ import annotations

import functools
import json
import os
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


@functools.lru_cache(maxsize=131_072)
def _wikilinks_of(body: str) -> tuple[str, ...]:
    return tuple(m.strip() for m in _WIKILINK_RE.findall(body))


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
        """Tên các note được [[liên kết]] trong body (memo theo thân — lint/search/dream đọc
        thuộc tính này cho MỌI trang nhiều lần mỗi lượt)."""
        return list(_wikilinks_of(self.body))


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

    def split(self, text: str) -> tuple[str, str]:
        # Truyền `handler=` thì `frontmatter.parse` BỎ bước detect() → note KHÔNG frontmatter mà có
        # dòng kẻ `---` bị coi đoạn giữa hai dòng kẻ là YAML: ScannerError (gate báo "YAML hỏng",
        # search/lint bỏ trang) hoặc âm thầm MẤT đoạn đầu thân. ValueError → parse() trả nguyên văn,
        # meta rỗng = đúng hành vi mặc định của thư viện. BOM (file PowerShell ghi) vẫn được nhận.
        text = text.lstrip("\ufeff")
        if not self.FM_BOUNDARY.match(text):
            raise ValueError("không có frontmatter")
        return super().split(text)


_FAST_YAML = _FastYAMLHandler()


_NOTE_CACHE: dict[str, tuple[int, int, dict[str, Any], str]] = {}
_RACY_NS = 2_000_000_000      # sửa trong 2 s gần nhất → KHÔNG tin cache (mtime nhảy nhịp ms)


def _copy_meta(meta: dict[str, Any]) -> dict[str, Any]:
    """Bản sao 2 tầng (dict + list/dict ở giá trị) — đủ cho mọi kiểu sửa meta trong code (gán khoá,
    `aliases.append`); rẻ hơn nhiều `copy.deepcopy` đệ quy (đo: là phần lớn chi phí đọc cache)."""
    return {k: (list(v) if isinstance(v, list) else dict(v) if isinstance(v, dict) else v)
            for k, v in meta.items()}


def load_note(path: str | Path, *, stat: os.stat_result | None = None) -> Note:
    """Đọc note; cache trong tiến trình theo (mtime_ns, size) — chỉ parse YAML file đổi/mới.

    Đo radar-vault: mỗi lượt đọc lại 18,5k note thô + 1,5k trang tốn ~8 s chỉ để parse YAML, dù hầu
    hết không đổi; MCP server sống lâu nên lần gọi sau gần như miễn phí. Trả BẢN SAO `meta` (có code
    sửa meta tại chỗ, vd ledger) để không làm bẩn cache; `body` là str bất biến nên dùng chung.
    ``stat``: kết quả stat có sẵn (từ `os.scandir`) → khỏi gọi stat lần hai.
    """
    import time

    p = Path(path)
    st = stat
    if st is None:
        try:
            st = os.stat(p)
        except OSError:
            st = None
    if st is not None:
        hit = _NOTE_CACHE.get(str(p))
        if hit is not None and hit[0] == st.st_mtime_ns and hit[1] == st.st_size:
            return Note(path=p, meta=_copy_meta(hit[2]), body=hit[3])
    post = frontmatter.load(str(path), handler=_FAST_YAML)
    meta = dict(post.metadata)
    if st is not None and time.time_ns() - st.st_mtime_ns > _RACY_NS:
        if len(_NOTE_CACHE) > 200_000:
            _NOTE_CACHE.clear()
        _NOTE_CACHE[str(p)] = (st.st_mtime_ns, st.st_size, _copy_meta(meta), post.content)
    return Note(path=p, meta=meta, body=post.content)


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


WRITE_GEN = [0]     # đếm lần ghi note trong tiến trình (vô hiệu snapshot đọc của wiki.base)


def save_note(note: Note, path: str | Path = None) -> None:
    """Lưu note vào file (cập nhật frontmatter + body).

    Giữ THỨ TỰ field như trong `meta` và đặt `type:` lên dòng đầu (quy ước _SCHEMA) — YAML dump
    mặc định sort key sẽ xáo mọi note mỗi lần ghi.
    """
    WRITE_GEN[0] += 1                 # cửa sổ page_snapshot thấy có ghi → đọc lại trang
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
