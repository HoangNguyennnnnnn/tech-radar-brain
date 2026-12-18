"""Nền: đường dẫn vault/_Wiki/_meta, duyệt trang, log.md + query stream, fact pins."""

from __future__ import annotations

import contextlib
import datetime
import functools
import re
from pathlib import Path

from ..vault_io import WRITE_GEN, Note, iter_notes, load_note

WIKI_SUBDIR = "_Wiki"


# Trang ĐIỀU HƯỚNG/meta (bản đồ, hướng dẫn): không phải tri thức từ nguồn → loại khỏi
# orphan / weak-tie / coverage để không gây nhiễu lint & dream.
_NAV_TYPES = {"moc", "guide"}

# Trần thân trang (ký tự). Trang hợp lệ lớn nhất đo được: 20,9k (KV Cache); bản đặc tả ERCF Gemini
# dồn vào 1 trang là 36k. Dùng chung cho guard ghi (`content_guard`) và lint (`oversized_pages`).
MAX_PAGE_CHARS = 25_000


# Không cắt nguồn trong prompt — model compile ~1M ctx. 2-phase vẫn chunk để extract ổn định.
_SRC_LIMIT: int | None = None  # None = không trần


def _clip(text: str, limit: int | None = _SRC_LIMIT) -> str:
    """Cắt chuỗi nếu có limit; ``None`` → trả nguyên văn."""
    if limit is None or limit <= 0:
        return text
    return text[:limit]


# ── đường dẫn ─────────────────────────────────────────────────────────────────

def vault_root(vault: str | Path) -> Path:
    """`Path(vault).resolve()` có memo: lint/drift/ledger gọi cho MỖI nguồn MỖI trang — đo 28k lần
    syscall realpath, 1,2 s/lint ở 2k trang. Gốc vault không đổi trong một tiến trình."""
    return _resolve_cached(str(vault))


@functools.lru_cache(maxsize=256)
def _resolve_cached(vault: str) -> Path:
    return Path(vault).resolve()


def wiki_dir(vault: str | Path) -> Path:
    return Path(vault) / WIKI_SUBDIR


def meta_dir(vault: str | Path) -> Path:
    """File hệ thống (index/log/_SCHEMA/_Persona) tách riêng → KHÔNG lẫn vào graph kiến thức."""
    return wiki_dir(vault) / "_meta"


def index_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "index.md"


def log_path(vault: str | Path) -> Path:
    return meta_dir(vault) / "log.md"


def lock_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".write.lock"


_LOCK_DEPTH: dict[str, int] = {}     # tái nhập TRONG cùng tiến trình (merge_page → write_page…)


@contextlib.contextmanager
def vault_lock(vault: str | Path, *, timeout: float = 10.0, stale: float = 60.0):
    """Khoá GHI cấp vault, hiệu lực LIÊN TIẾN TRÌNH — bọc cả chuỗi đọc-sửa-ghi của một trang.

    Điểm yếu #9: MCP là mặt phẳng ĐA CLIENT (Claude Code · Antigravity · Cursor) trên cùng 1 vault,
    lại còn job đêm (`nightly.yml`) chạy `repair --apply`. Hai bên cùng `wiki_update` một trang thì
    bên ghi sau ĐÈ mất phần bổ sung của bên kia, âm thầm. Khoá này tuần tự hoá chúng.

    Cơ chế: tạo file khoá bằng `O_CREAT|O_EXCL` (nguyên tử trên cả Windows/POSIX, không cần dep).
    · Khoá cũ hơn `stale` giây ⇒ chủ khoá đã chết (Ctrl+C, crash) → giành lấy, không treo mãi.
    · Chờ quá `timeout` ⇒ `TimeoutError` để caller báo lỗi cho agent thử lại — KHÔNG ghi đè bừa.
    · Tái nhập trong cùng tiến trình chỉ tăng bộ đếm (các primitive gọi lồng nhau).
    """
    import os
    import time

    key = str(Path(vault).resolve())
    if _LOCK_DEPTH.get(key):
        _LOCK_DEPTH[key] += 1
        try:
            yield
        finally:
            _LOCK_DEPTH[key] -= 1
        return
    path = lock_path(vault)
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + timeout
    while True:
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, f"{os.getpid()} {datetime.datetime.now().isoformat()}".encode())
            os.close(fd)
            break
        except FileExistsError:
            try:
                age = time.time() - path.stat().st_mtime
            except OSError:
                continue                      # chủ khoá vừa nhả giữa lúc ta xem → thử lại ngay
            if age > stale:
                path.unlink(missing_ok=True)  # khoá mồ côi (tiến trình chết) → giành
                continue
            if time.monotonic() > deadline:
                raise TimeoutError(
                    f"vault đang bị tiến trình khác ghi ({path.read_text(errors='ignore')[:60]}) "
                    f"— chờ {timeout:g}s không được; thử lại sau"
                ) from None
            time.sleep(0.05)
    _LOCK_DEPTH[key] = 1
    try:
        yield
    finally:
        _LOCK_DEPTH.pop(key, None)
        path.unlink(missing_ok=True)


def read_snapshot(fn):
    """Decorator: chạy hàm ĐỌC trong `page_snapshot` (đối số đầu là vault)
    → cả lượt chỉ nạp trang MỘT lần."""
    import functools

    @functools.wraps(fn)
    def wrapper(vault, *args, **kwargs):
        with page_snapshot(vault):
            return fn(vault, *args, **kwargs)

    return wrapper


def locked_write(fn):
    """Decorator: chạy hàm ghi trong `vault_lock` (đối số ĐẦU TIÊN phải là vault).

    Dùng cho cả hàm ghi vật lý (`write_page`) lẫn primitive ĐỌC-SỬA-GHI (`save_page`/`merge_page`/
    `supersede_claim`) — khoá tái nhập nên lồng nhau vô hại, mà chuỗi đọc-sửa-ghi vẫn nguyên khối.
    """
    import functools

    @functools.wraps(fn)
    def wrapper(vault, *args, **kwargs):
        with vault_lock(vault):
            return fn(vault, *args, **kwargs)

    return wrapper


_PAGE_SNAP: dict[str, list] = {}      # vault → [depth, pages] trong cửa sổ CHỈ-ĐỌC


@contextlib.contextmanager
def page_snapshot(vault: str | Path):
    """Cửa sổ CHỈ-ĐỌC: mọi `iter_wiki_pages` bên trong dùng CHUNG một lần đọc đĩa.

    Vì sao: profile `query_context` cho thấy nó nạp lại toàn bộ trang **3 lần mỗi câu** — một lần ở
    chính nó, một lần trong `search`, một lần trong `_page_vectors` — tức parse YAML 445 trang ×3.
    Trong cửa sổ này KHÔNG ai ghi (đường truy hồi thuần đọc) nên chụp 1 lần là đủ.

    ⚠️ CHỈ bọc đoạn đọc: trang được trả về là CÙNG object, và thay đổi trên đĩa giữa cửa sổ sẽ
    không thấy. Đường ghi (`save_page`…) đã có `vault_lock`, đừng bọc chung.
    """
    key = str(Path(vault).resolve())
    slot = _PAGE_SNAP.get(key)
    if slot is not None:
        slot[0] += 1
        try:
            yield
        finally:
            slot[0] -= 1
        return
    _PAGE_SNAP[key] = [1, None, -1]          # [độ sâu, trang, thế hệ ghi lúc đọc]
    try:
        yield
    finally:
        _PAGE_SNAP.pop(key, None)


def iter_wiki_pages(vault: str | Path) -> list[Note]:
    """Trang wiki = mọi .md trong _Wiki/ TRỪ thư mục _meta (file hệ thống)."""
    if (slot := _PAGE_SNAP.get(str(Path(vault).resolve()))) is not None:
        if slot[1] is None or slot[2] != WRITE_GEN[0]:      # có ghi trong cửa sổ → đọc lại
            slot[1], slot[2] = _read_wiki_pages(vault), WRITE_GEN[0]
        return slot[1]
    return _read_wiki_pages(vault)


def _read_wiki_pages(vault: str | Path) -> list[Note]:
    wd = wiki_dir(vault)
    if not wd.exists():
        return []
    # os.scandir: DirEntry trên Windows mang sẵn stat → `load_note` khỏi stat lần 2 (rglob + stat
    # riêng từng file là nửa thời gian một lượt search ở 2k trang). Bỏ thư mục `_meta` ở mọi cấp,
    # thứ tự = sorted(Path) như rglob cũ. Không `resolve()` (syscall realpath từng trang).
    import os

    skip = meta_dir(vault).name
    found: dict[Path, os.stat_result] = {}
    stack = [str(wd)]
    while stack:
        with os.scandir(stack.pop()) as it:
            for e in it:
                if e.is_dir(follow_symlinks=False):
                    if e.name != skip:
                        stack.append(e.path)
                elif e.name.endswith(".md"):
                    found[Path(e.path)] = e.stat()
    return [load_note(p, stat=found[p]) for p in sorted(found)]


def corpus_memo(fn):
    """Memo kết quả của `fn(pages)` theo (tên, thân, aliases) của MỌI trang — cấu trúc dẫn xuất
    (bản đồ alias, đồ thị link) không dựng lại ở mỗi câu hỏi/lần ghi khi trang không đổi.

    Khoá rẻ: `load_note` trả CÙNG đối tượng str cho trang không đổi nên băm/so sánh chuỗi dùng
    hash đã nhớ + so định danh. Giữ tối đa 8 kết quả (vài vault/tập lọc). Kết quả DÙNG CHUNG —
    caller không được sửa nó (đã rà: không ai sửa)."""
    import functools

    memo: dict = {}

    def _key(p: Note) -> tuple:
        a = p.meta.get("aliases", p.meta.get("alias")) or ()
        return p.title, p.body, ((a,) if isinstance(a, str) else tuple(map(str, a)))

    @functools.wraps(fn)
    def wrapper(pages, *args, **kwargs):
        key = (tuple(_key(p) for p in pages), args, tuple(sorted(kwargs.items())))
        if key in memo:
            return memo[key]
        if len(memo) >= 8:
            memo.pop(next(iter(memo)))
        memo[key] = out = fn(pages, *args, **kwargs)
        return out
    return wrapper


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
    """Nguồn raw = note ngoài _Wiki (đọc, không sửa). Cần THÂN note; chỉ cần tên/nguồn/cờ nhạy cảm
    thì dùng `rawindex.raw_entries` (bền, không parse lại). `iter_notes` đã loại `_Wiki` qua
    IGNORED_DIRS — lọc `resolve()` từng file cũ tốn 3 s/18,5k note mà không loại thêm gì."""
    return list(iter_notes(vault))
