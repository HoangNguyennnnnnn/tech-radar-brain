"""Chỉ mục BỀN cho note thô (ngoài `_Wiki/`): `_Wiki/_meta/.raw_index.sqlite` (sqlite3).

Vì sao: đo 2026-10-04 trên radar-vault (18.535 note thô), mọi đường cần "tên + URL nguồn + cờ
nhạy cảm" của note thô đều parse YAML TOÀN BỘ note mỗi lần gọi — `build_link_sanitize_ctx` (chạy ở
MỖI lần ghi trang) 7,75 s, `search_raw` (MỖI câu hỏi) 9,46 s, `lint` 23,5 s (12 s parse + 13 s quét
privacy). Note thô gần như bất biến, nên chỉ cần parse một lần rồi giữ lại.

Làm mới tăng dần: `os.scandir` + stat (0,07 s / 18,5k file), parse lại CHỈ file mới/đổi, xoá dòng
của file đã mất. File vừa sửa trong `_RACY_SECONDS` không được tin là "sạch" (như racy-git: mtime
trên Windows nhảy theo nhịp vài ms) → lần sau quét lại. Là CACHE: hỏng/khác phiên bản → dựng lại.
"""

from __future__ import annotations

import contextlib
import os
import re
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path

from ..vault_io import IGNORED_DIRS, load_note
from .base import meta_dir

_VERSION = "2"
_RACY_SECONDS = 2.0


@dataclass(frozen=True)
class RawEntry:
    path: Path
    title: str
    source: str
    sensitive: bool


def db_path(vault: str | Path) -> Path:
    return meta_dir(vault) / ".raw_index.sqlite"


def _connect(vault: str | Path) -> sqlite3.Connection:
    p = db_path(vault)
    p.parent.mkdir(parents=True, exist_ok=True)
    for attempt in (1, 2):
        con = sqlite3.connect(p, timeout=10)
        try:
            con.execute("PRAGMA journal_mode=WAL")
            con.execute("CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT)")
            ver = con.execute("SELECT v FROM meta WHERE k='version'").fetchone()
            if ver is None or ver[0] != _VERSION:
                con.executescript(
                    "DROP TABLE IF EXISTS notes; DROP TABLE IF EXISTS notes_fts;"
                    "CREATE TABLE notes(path TEXT PRIMARY KEY, mtime_ns INTEGER, size INTEGER,"
                    " title TEXT, source TEXT, sensitive INTEGER, blob TEXT);")
                con.execute("INSERT OR REPLACE INTO meta VALUES('version', ?)", (_VERSION,))
                con.commit()
            return con
        except sqlite3.DatabaseError:
            con.close()                               # Windows: phải đóng mới xoá được file
            if attempt == 2:
                raise
            with contextlib.suppress(OSError):        # cache hỏng → xoá, dựng lại
                for suffix in ("", "-wal", "-shm"):
                    Path(f"{p}{suffix}").unlink()
    raise RuntimeError("unreachable")


def _scan(vault: str | Path) -> dict[str, tuple[int, int]]:
    """Note thô = mọi .md ngoài thư mục hệ thống (cùng tập với `vault_io.iter_notes`).

    `os.scandir`: trên Windows DirEntry mang sẵn stat (không thêm syscall) → 0,07 s / 18,5k file,
    đủ rẻ để quét MỖI lần gọi — luôn đúng kể cả khi tiến trình khác vừa capture note mới."""
    root = Path(vault)
    out: dict[str, tuple[int, int]] = {}
    stack = [str(root)]
    while stack:
        with contextlib.suppress(OSError), os.scandir(stack.pop()) as it:
            for e in it:
                if e.is_dir(follow_symlinks=False):
                    if e.name not in IGNORED_DIRS:
                        stack.append(e.path)
                elif e.name.endswith(".md"):
                    with contextlib.suppress(OSError):
                        st = e.stat()
                        out[os.path.relpath(e.path, root)] = (st.st_mtime_ns, st.st_size)
    return out


def refresh(vault: str | Path) -> sqlite3.Connection:
    """Đồng bộ chỉ mục với đĩa (tăng dần). Trả connection đã mở (caller đóng)."""
    from .privacy import is_sensitive_note

    con = _connect(vault)
    disk = _scan(vault)
    known = {r[0]: (r[1], r[2]) for r in con.execute("SELECT path, mtime_ns, size FROM notes")}
    gone = [p for p in known if p not in disk]
    racy_before = time.time_ns() - int(_RACY_SECONDS * 1e9)
    todo = [p for p, st in disk.items() if known.get(p) != st]
    with con:
        for p in gone:
            con.execute("DELETE FROM notes WHERE path=?", (p,))
        for rel in todo:
            full = Path(vault) / rel
            try:
                n = load_note(full)
            except (OSError, ValueError, UnicodeDecodeError):
                continue
            mtime, size = disk[rel]
            # File vừa sửa: lưu mtime giả (-1) → lần refresh sau chắc chắn parse lại.
            stored = mtime if mtime < racy_before else -1
            con.execute("INSERT OR REPLACE INTO notes VALUES(?,?,?,?,?,?,?)", (
                rel, stored, size, n.title, str(n.meta.get("source") or "").strip(),
                int(is_sensitive_note(n)), f"{n.title} {n.body}".lower()))
    return con


def raw_entries(vault: str | Path) -> list[RawEntry]:
    """Tên + URL nguồn + cờ nhạy cảm của MỌI note thô — không parse lại file không đổi."""
    con = refresh(vault)
    try:
        root = Path(vault)
        return [RawEntry(root / p, t, s, bool(sens)) for p, t, s, sens in con.execute(
            "SELECT path, title, source, sensitive FROM notes ORDER BY path")]
    finally:
        con.close()


def raw_term_hits(vault: str | Path, terms: set[str]) -> dict[Path, int]:
    """Note thô → SỐ từ trong `terms` xuất hiện như CHUỖI CON trong `lower(title + ' ' + body)` —
    đúng phép `t in blob` của vòng quét cũ, nhưng một câu SQL `instr()` chạy ở tầng C trên cột
    `blob` lưu sẵn, không parse lại 18,5k file YAML mỗi câu hỏi (9,46 s → ~0,1 s ở radar-vault).

    Đã thử FTS5 token: khớp tiền tố TOKEN làm mất ca 'hermes' trong tiêu đề dính liền
    'NousResearchHermes-3…' (đo trên 15 câu: 8 câu đổi thứ hạng) → bỏ. ponytail: vẫn quét O(N)
    văn bản (ở C); quá ~100k note thì thêm bảng FTS5 tokenizer trigram cho từ ≥3 ký tự."""
    toks = sorted({t for t in terms if t})
    if not toks:
        return {}
    con = refresh(vault)
    try:
        hit = " + ".join("(instr(blob, ?) > 0)" for _ in toks)
        rows = con.execute(f"SELECT path, c FROM (SELECT path, {hit} AS c FROM notes) "
                           "WHERE c > 0", toks).fetchall()
    finally:
        con.close()
    root = Path(vault)
    return {root / p: c for p, c in rows}


def raw_term_scores(
    vault: str | Path, terms: set[str], *, title_boost: float = 1.0,
) -> tuple[dict[Path, float], dict[str, float]]:
    """Note thô → điểm BM25-lite: Σ IDF(từ khớp) (+ thưởng khi từ nằm trong TIÊU ĐỀ).

    Vì sao (đo 2026-12-07, radar-vault 24k note, 40 câu sinh từ nguồn thô): xếp theo SỐ từ khớp
    (`raw_term_hits`) coi 'ai'/'model'/'trong' nặng ngang 'catmil'/'nfs2root' → đúng note chỉ lọt
    top-5 ở 30/40 câu. IDF hạ từ phổ biến về ~0, tên riêng hiếm nổi lên. Vẫn so CHUỖI CON (giữ ca
    'hermes' trong 'NousResearchHermes'), cùng một câu SQL `instr()` ở tầng C. Trả (điểm, idf)
    để caller chấm cửa sổ bằng cùng trọng số."""
    import math

    toks = sorted({t for t in terms if t})
    if not toks:
        return {}, {}
    con = refresh(vault)
    try:
        n_total = con.execute("SELECT COUNT(*) FROM notes").fetchone()[0] or 1
        cols = ", ".join("(instr(blob, ?) > 0)" for _ in toks)
        tcols = ", ".join("(instr(lower(title), ?) > 0)" for _ in toks)
        any_hit = " OR ".join("instr(blob, ?) > 0" for _ in toks)
        rows = con.execute(
            f"SELECT path, {cols}, {tcols} FROM notes WHERE {any_hit}",
            [*toks, *toks, *toks]).fetchall()
    finally:
        con.close()
    k = len(toks)
    df = [0] * k
    for r in rows:
        for i in range(k):
            df[i] += r[1 + i]
    idf = {t: math.log(1 + (n_total - df[i] + 0.5) / (df[i] + 0.5)) for i, t in enumerate(toks)}
    root = Path(vault)
    out: dict[Path, float] = {}
    for r in rows:
        sc = 0.0
        for i, t in enumerate(toks):
            if r[1 + i]:
                sc += idf[t] * (1.0 + (title_boost if r[1 + k + i] else 0.0))
        out[root / r[0]] = sc
    return out, idf


def raw_grep(vault: str | Path, rx: re.Pattern[str], literal: str = "") -> dict[Path, int]:
    """Note thô KHÔNG nhạy cảm có khớp `rx` (phải IGNORECASE: `blob` đã hạ chữ thường) → số lần
    khớp. `literal` (chữ thường): lọc trước bằng `instr()` ở tầng C, chỉ chạy regex Python trên note
    chứa nó — grep chuỗi thường nhanh như `raw_term_hits`; regex thì quét blob lưu sẵn, không parse
    lại file."""
    con = refresh(vault)
    try:
        con.create_function("nmatch", 1, lambda b: len(rx.findall(b or "")))
        sql, args = "SELECT path, nmatch(blob) FROM notes WHERE sensitive = 0", ()
        if literal:
            sql, args = f"{sql} AND instr(blob, ?) > 0", (literal,)
        rows = [(p, n) for p, n in con.execute(sql, args) if n]
    finally:
        con.close()
    root = Path(vault)
    return {root / p: n for p, n in rows}
