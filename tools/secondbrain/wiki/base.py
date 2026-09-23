"""Nền: đường dẫn vault/_Wiki/_meta, duyệt trang, log.md + query stream, fact pins."""

from __future__ import annotations

import datetime
import re
from pathlib import Path

from ..vault_io import Note, iter_notes, load_note

WIKI_SUBDIR = "_Wiki"


# Trang ĐIỀU HƯỚNG/meta (bản đồ, hướng dẫn): không phải tri thức từ nguồn → loại khỏi
# orphan / weak-tie / coverage để không gây nhiễu lint & dream.
_NAV_TYPES = {"moc", "guide"}


# Không cắt nguồn trong prompt — model compile ~1M ctx. 2-phase vẫn chunk để extract ổn định.
_SRC_LIMIT: int | None = None  # None = không trần


def _clip(text: str, limit: int | None = _SRC_LIMIT) -> str:
    """Cắt chuỗi nếu có limit; ``None`` → trả nguyên văn."""
    if limit is None or limit <= 0:
        return text
    return text[:limit]


# ── đường dẫn ─────────────────────────────────────────────────────────────────

def wiki_dir(vault: str | Path) -> Path:
    return Path(vault) / WIKI_SUBDIR


def meta_dir(vault: str | Path) -> Path:
    """File hệ thống (index/log/_SCHEMA/_Persona) tách riêng → KHÔNG lẫn vào graph kiến thức."""
    return wiki_dir(vault) / "_meta"


def index_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "index.md"


def log_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "log.md"


def iter_wiki_pages(vault: str | Path) -> list[Note]:
    """Trang wiki = mọi .md trong _Wiki/ TRỪ thư mục _meta (file hệ thống)."""
    wd = wiki_dir(vault)
    if not wd.exists():
        return []
    # So sánh trên đường dẫn TƯƠNG ĐỐI (rglob luôn trả path dựng từ chính `wd`) thay vì
    # `p.resolve()`: resolve gọi syscall realpath cho TỪNG trang — 454 lần/câu query, ~10% thời
    # gian một lượt search.
    return [
        load_note(p) for p in sorted(wd.rglob("*.md"))
        if meta_dir(vault).name not in p.relative_to(wd).parts
    ]


def _is_active(note: Note) -> bool:
    """Trang còn HIỆU LỰC (vào retrieval): không trong `archive/`, status ≠ archived/superseded.
    (Temporal hygiene: lỗi thời → loại khỏi tra cứu mặc định, KHÔNG xoá — giữ lịch sử.)"""
    if note.path.parent.name == "archive":
        return False
    return str(note.meta.get("status", "")) not in ("archived", "superseded")


# ── Fact pins bền (WiCER monotonicity-lite) ──────────────────────────────────
# Paper WiCER: fact đã pin không được mất lại. Ta lưu ở `_meta/.fact_pins.json`
# theo key = tên trang (consolidate) hoặc ledger path nguồn (ingest) → nhồi lại
# lần compile/refresh sau.


def fact_pins_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".fact_pins.json"


def load_fact_pins(vault: str | Path) -> dict[str, list[str]]:
    import json

    p = fact_pins_path(vault)
    if not p.exists():
        return {}
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return {}
    if not isinstance(raw, dict):
        return {}
    out: dict[str, list[str]] = {}
    for k, v in raw.items():
        if isinstance(k, str) and isinstance(v, list):
            facts = [str(x).strip() for x in v if str(x).strip()]
            if facts:
                out[k] = facts[:40]
    return out


def get_fact_pins(vault: str | Path, key: str) -> list[str]:
    return list(load_fact_pins(vault).get(key, []))


def add_fact_pins(vault: str | Path, key: str, facts: list[str], *, cap: int = 40) -> list[str]:
    """Gộp fact mới vào sổ pin bền (dedupe, giữ thứ tự, tối đa ``cap``). Trả list sau gộp."""
    import json

    key = (key or "").strip()
    if not key or not facts:
        return get_fact_pins(vault, key)
    book = load_fact_pins(vault)
    cur = list(book.get(key, []))
    seen = {f.casefold() for f in cur}
    for f in facts:
        f = str(f).strip()
        if not f or f.casefold() in seen:
            continue
        cur.append(f)
        seen.add(f.casefold())
    cur = cur[:cap]
    book[key] = cur
    p = fact_pins_path(vault)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(book, ensure_ascii=False, indent=0), encoding="utf-8")
    except OSError:
        pass
    return cur


# ── log ───────────────────────────────────────────────────────────────────────

def log_event(vault: str | Path, op: str, title: str, detail: str = "") -> None:
    """Append 1 dòng vào log.md theo format parse được bằng grep '^## \\['."""
    today = datetime.date.today().isoformat()
    lp = log_path(vault)
    lp.parent.mkdir(parents=True, exist_ok=True)
    entry = f"\n## [{today}] {op} | {title}\n"
    if detail:
        entry += f"{detail}\n"
    with lp.open("a", encoding="utf-8") as f:
        f.write(entry)


def recent_log(vault: str | Path, n: int = 5) -> list[str]:
    lp = log_path(vault)
    if not lp.exists():
        return []
    heads = [ln for ln in lp.read_text(encoding="utf-8").splitlines() if ln.startswith("## [")]
    return heads[-n:]


def embcache_path(vault: str | Path):
    """Cache vector dùng chung (wiki search + auto-link). Derived, gitignored."""
    return meta_dir(vault) / ".embcache.json"


# ── Link chéo vault (stub radar → trang vault cá nhân) ─────────────────────────
# `[nhãn](obsidian://open?vault=X&file=_Wiki/T.md)` — [[link]] không resolve xuyên vault nên dùng
# deep-link. Group: 1 nhãn · 2 URI · 3 tên vault (quoted) · 4 đường dẫn file (quoted).
DEEPLINK_RE = re.compile(r"\[([^\]]*)\]\((obsidian://open\?vault=([^&)\s]+)&file=([^)\s]+))\)")


def deeplink(vault_name: str, title: str) -> str:
    """URI Obsidian mở trang `title` trong vault tên `vault_name`."""
    from urllib.parse import quote

    return f"obsidian://open?vault={quote(vault_name)}&file={quote(f'{WIKI_SUBDIR}/{title}.md')}"


def deeplink_target(m: re.Match[str]) -> tuple[str, str]:
    """Match của DEEPLINK_RE → (tên vault, đường dẫn file) đã giải mã."""
    from urllib.parse import unquote

    return unquote(m.group(3)), unquote(m.group(4))


def sibling_vaults(vault: str | Path) -> list[Path]:
    """Vault anh em cùng thư mục cha (vd `vault/` ↔ `radar-vault/`) — nơi có thể chứa deep-link
    tới vault này."""
    me = Path(vault).resolve()
    return [d for d in sorted(me.parent.iterdir())
            if d.is_dir() and d != me and (d / WIKI_SUBDIR).is_dir()]


# ── Reactive CEGAR / Hybrid Wiki-RAG (WiCER query-driven + LLM-Wiki source dig) ──
# Wiki nhẹ trả lời trước; thiếu → quét RAW; fact vừa cứu → pin + merge wiki (lần sau khỏi quét).


def query_stream_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".query_stream.jsonl"


def log_query_stream(vault: str | Path, question: str, meta: dict | None = None) -> None:
    """Ghi Real Query Stream (WiCER): câu hỏi thật = probe miễn phí cho refinement."""
    import json

    p = query_stream_path(vault)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        row = {
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "q": (question or "")[:500],
            **(meta or {}),
        }
        with p.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    except OSError:
        pass


def all_notes_outside_wiki(vault: str | Path) -> list[Note]:
    """Nguồn raw = note ngoài _Wiki (đọc, không sửa)."""
    wd = wiki_dir(vault).resolve()
    return [n for n in iter_notes(vault) if wd not in n.path.resolve().parents]
