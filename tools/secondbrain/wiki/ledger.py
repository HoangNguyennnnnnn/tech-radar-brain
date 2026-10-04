"""Provenance: sổ nguồn đã ingest (frontmatter + ledger JSON), đọc nguồn raw theo trích dẫn."""

from __future__ import annotations

import re
from pathlib import Path

from ..vault_io import Note, load_note, save_note
from .base import meta_dir, vault_root


def _ingest_ledger(vault: str | Path) -> Path:
    return meta_dir(vault) / ".ingest_ledger.json"


def _src_hash(src: Note) -> str:
    import hashlib

    return hashlib.sha1(src.body.encode("utf-8")).hexdigest()


def _ledger_key(vault: str | Path, path: str | Path) -> str:
    """Key ổn định cho ledger: path tương đối vault, luôn '/' (không phụ thuộc CWD / OS).

    Trước đây `str(src.path)` lúc relative lúc absolute → web (cwd=web/) resolve sai → note
    ĐÃ nạp hiện 'chưa nạp'. Chuẩn hoá: bỏ tiền tố tên thư mục vault nếu key kiểu repo-relative
    (`vault/00_Inbox/...` → `00_Inbox/...`), tuyệt đối → relative_to(vault).
    """
    vault_r = vault_root(vault)
    raw = str(path).replace("\\", "/")
    p = Path(raw)
    if p.is_absolute():
        try:                                   # đa số đã dựng từ gốc đã resolve → khỏi realpath
            return p.relative_to(vault_r).as_posix()
        except ValueError:
            pass
        try:
            return p.resolve().relative_to(vault_r).as_posix()
        except ValueError:
            return p.as_posix()
    # Relative: có thể là `00_Inbox/x.md` (đúng) hoặc `vault/00_Inbox/x.md` (repo-relative cũ).
    parts = list(Path(raw).parts)
    while parts and parts[0] == vault_r.name:
        parts = parts[1:]
    return Path(*parts).as_posix() if parts else Path(".").as_posix()


def _load_ledger(vault: str | Path, *, rewrite: bool = True) -> dict[str, str]:
    """Đọc ledger + gộp key cũ (abs/rel/backslash) về dạng vault-relative posix."""
    import json

    ledger_file = _ingest_ledger(vault)
    raw: dict[str, str] = {}
    if ledger_file.exists():
        try:
            raw = json.loads(ledger_file.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            raw = {}
    out: dict[str, str] = {}
    for k, h in raw.items():
        if not isinstance(k, str) or not isinstance(h, str):
            continue
        out[_ledger_key(vault, k)] = h
    # Tự migrate file nếu key cũ lệch → lần sau mọi process (kể cả cwd khác) đọc đúng.
    if rewrite and out and set(out) != set(raw):
        _save_ledger(vault, out)
    return out


def _save_ledger(vault: str | Path, ledger: dict[str, str]) -> None:
    import json

    ledger_file = _ingest_ledger(vault)
    try:
        ledger_file.parent.mkdir(parents=True, exist_ok=True)
        ledger_file.write_text(json.dumps(ledger, ensure_ascii=False, indent=0), encoding="utf-8")
    except OSError:
        pass


def _resolve_in_vault(vault: str | Path, path: str | Path) -> Path:
    """Resolve path note trong vault — chịu abs, vault-relative, hoặc cwd-relative `vault/...`.

    Tránh ghép đôi: `vault` + `vault/00_Inbox/x.md` → `vault/vault/00_Inbox/...` (ảo) khiến
    is_source_ingested luôn False dù ledger/frontmatter đúng.
    """
    vault_r = vault_root(vault)
    p = Path(path)
    if p.is_absolute():
        return p.resolve()
    # 1) Đã là path trong vault (00_Inbox/x.md).
    cand = vault_r / p
    if cand.exists():
        return cand.resolve()
    # 2) Bỏ tiền tố tên thư mục vault (repo-relative / glob từ Path('vault/00_Inbox')).
    parts = list(p.parts)
    while parts and parts[0] == vault_r.name:
        parts = parts[1:]
    if parts:
        cand2 = vault_r / Path(*parts)
        if cand2.exists():
            return cand2.resolve()
    # 3) Resolve theo CWD (hiếm).
    try:
        resolved = p.resolve()
        if resolved.exists():
            return resolved
    except OSError:
        pass
    return cand  # caller xử lý NotFound


def is_source_ingested(
    vault: str | Path, path: str | Path, *, content_hash: str | None = None,
) -> bool:
    """Đã nạp? Frontmatter `wiki_status: ingested` (nguồn sự thật, đồng bộ MCP/web) HOẶC ledger.

    Nếu truyền `content_hash`: chỉ coi đã nạp khi hash khớp (nguồn đổi → phải nạp lại).
    Không truyền hash (UI list): frontmatter/ledger có mặt là đủ.
    """
    p = _resolve_in_vault(vault, path)
    # 1) Frontmatter trên note — nhìn thấy trong Obsidian/MCP, không phụ thuộc CWD.
    try:
        note = load_note(p)
        if str(note.meta.get("wiki_status", "")).lower() == "ingested":
            if content_hash is None:
                return True
            if note.meta.get("ingested_hash") == content_hash:
                return True
    except (OSError, ValueError):
        pass
    # 2) Ledger (idempotent skip + tương thích bản cũ).
    key = _ledger_key(vault, p)
    h = _load_ledger(vault).get(key)
    if h is None:
        return False
    return content_hash is None or h == content_hash


def mark_source_ingested(
    vault: str | Path, path: str | Path, content_hash: str | None = None,
) -> dict:
    """Đóng dấu nguồn ĐÃ nạp: frontmatter trên note + ledger (canonical key).

    Chỉ ghi 3 field meta (`wiki_status` / `ingested_at` / `ingested_hash`) — KHÔNG đụng body.
    Dùng chung CLI / web / MCP → mọi mặt đồng bộ.
    """
    import datetime as _dt

    p = _resolve_in_vault(vault, path)
    if content_hash is None:
        try:
            content_hash = _src_hash(load_note(p))
        except (OSError, ValueError):
            content_hash = ""
    # Frontmatter stamp (nguồn sự thật cho UI/MCP).
    stamped = False
    try:
        note = load_note(p)
        note.meta["wiki_status"] = "ingested"
        note.meta["ingested_at"] = _dt.date.today().isoformat()
        if content_hash:
            note.meta["ingested_hash"] = content_hash
        save_note(note)
        stamped = True
    except (OSError, ValueError):
        stamped = False
    # Ledger (skip khi hash chưa đổi).
    key = _ledger_key(vault, p)
    ledger = _load_ledger(vault)
    ledger[key] = content_hash or ledger.get(key, "")
    _save_ledger(vault, ledger)
    return {"path": key, "stamped": stamped, "hash": content_hash}


def cite_slug(cite: str) -> str:
    """1 mục `sources=` (mọi thời kỳ: `[[slug|nhãn]]`, `00_Inbox/x.md`, slug) → SLUG so sánh được.
    Dùng để đối chiếu nguồn bất kể trang cũ còn ghi kiểu wikilink (quy ước cũ) hay slug trơn."""
    m = re.search(r"\[\[([^\]|#]+)", str(cite))
    return Path((m.group(1) if m else str(cite)).strip()).stem


def _resolve_source_cite(vault: str | Path, cite: str) -> Path | None:
    """Resolve 1 mục `sources=` → file raw nếu có: `[[slug|nhãn]]` / slug / `00_Inbox/x.md`."""
    m = re.search(r"\[\[([^\]|#]+)", str(cite))
    slug = (m.group(1) if m else str(cite)).strip()
    if not slug:
        return None
    vault_r = vault_root(vault)
    inbox = vault_r / "00_Inbox"
    cand = inbox / f"{Path(slug).name}.md"
    if not cand.exists():
        alt = vault_r / slug
        if alt.suffix != ".md":
            alt = alt.with_suffix(".md") if alt.suffix == "" else alt
        cand = alt if alt.exists() else inbox / f"{slug}.md"
    return cand if cand.exists() else None


def load_raw_sources(vault: str | Path, sources: list | None) -> list[Note]:
    """Đọc note raw từ frontmatter `sources=` (bỏ trùng path). Dùng cho consolidate/WiCER."""
    out: list[Note] = []
    seen: set[str] = set()
    for s in sources or []:
        p = _resolve_source_cite(vault, str(s))
        if p is None:
            continue
        key = str(p.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            out.append(load_note(p))
        except (OSError, ValueError):
            continue
    return out


def _bundle_raw_notes(raws: list[Note], *, budget: int | None = None) -> Note | None:
    """Gộp nhiều raw thành 1 Note giả lập. ``budget=None`` → giữ nguyên toàn bộ."""
    if not raws:
        return None
    if budget is None:
        parts = [f"# {n.title}\n{n.body}" for n in raws]
        body = "\n\n---\n\n".join(parts)
    else:
        per = max(800, budget // len(raws))
        parts = [f"# {n.title}\n{n.body[:per]}" for n in raws]
        body = "\n\n---\n\n".join(parts)[:budget]
    return Note(path=raws[0].path, meta={"title": "raw-bundle"}, body=body)


def mark_sources_from_cites(vault: str | Path, sources: list[str] | None) -> list[str]:
    """Từ `sources=` của wiki_save/update → đóng dấu raw Inbox khớp slug (luồng MCP Antigravity)."""
    if not sources:
        return []
    marked: list[str] = []
    for s in sources:
        cand = _resolve_source_cite(vault, str(s))
        if cand is not None and "00_Inbox" in cand.parts:
            mark_source_ingested(vault, cand)
            marked.append(_ledger_key(vault, cand))
    return marked
