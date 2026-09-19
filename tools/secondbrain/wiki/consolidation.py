"""Dọn trang phình/mỏng: gộp các khối cập nhật, làm giàu từ raw (LLM hoặc 0-LLM)."""

from __future__ import annotations

import datetime
import re
from pathlib import Path

from ..vault_io import Note, load_note, save_note
from .base import _clip, add_fact_pins, get_fact_pins, iter_wiki_pages, log_event, wiki_dir
from .ingestion import _parse_pages, _seed_pins, _wicer_loop
from .ledger import _bundle_raw_notes, load_raw_sources
from .memory import merge_page
from .pages import (
    build_link_sanitize_ctx,
    rebuild_index,
    safe_title,
    sanitize_wikilinks,
    write_page,
)
from .text import _NUM_RE, _content_words


def _consolidate_prompt(
    note: Note,
    raws: list[Note],
    pinned: list[str],
    existing_titles: list[str],
) -> str:
    """Prompt gộp/tách/LÀM GIÀU: wiki hiện tại + NGUỒN RAW + fact đã pin (WiCER)."""
    avail = ", ".join(f"[[{t}]]" for t in sorted(existing_titles)[:80]) or "(chưa có)"
    pin_block = ""
    if pinned:
        pin_block = (
            "\n# BẮT BUỘC giữ các fact sau (có trong RAW / đã pin bền — đừng bỏ sót):\n"
            + "\n".join(f"- {f}" for f in pinned) + "\n"
        )
    # Không cắt — đưa full wiki + full RAW vào prompt (model ~1M ctx).
    raw_block = "(không resolve được file raw từ sources= — chỉ dựa trang wiki)"
    if raws:
        chunks = [f"## RAW: {n.title}\n{n.body}" for n in raws]
        raw_block = "\n\n".join(chunks)
    return (
        "Bạn là người bảo trì wiki theo pattern LLM-Wiki (Karpathy). Trang wiki dưới đây có thể "
        "bị LẶP ('## Cập nhật') HOẶC bị THIẾU fact so với NGUỒN RAW (nén quá đà). Hãy DỌN + "
        "LÀM GIÀU — ưu tiên KHÔNG MẤT thông tin từ RAW:\n"
        "- GỘP đoạn trùng nghĩa; xoá tiêu đề '## Cập nhật [..]'.\n"
        "- BỔ SUNG từ RAW mọi fact/số liệu benchmark/công thức ($...$/$$...$$)/bảng còn thiếu "
        "trên wiki — chép ĐÚNG số/ký hiệu, KHÔNG diễn giải bỏ số.\n"
        "- NẾU trang quá dài HOẶC gộp NHIỀU khái niệm → TÁCH: 1 trang chính + trang con, nối "
        "[[Tên trang]]. Mỗi trang GỌN (đủ nhỏ cho model yếu). Fact thuộc concept nào → đúng "
        "trang đó (không vứt fact khi tách).\n"
        "- GIỮ callout '> [!warning] Mâu thuẫn' và '## Đã thay thế (lịch sử)' nếu có.\n"
        f"- Trang chính PHẢI giữ đúng tên: {note.title}\n"
        "- Chỉ [[link]] tới trang ĐÃ CÓ bên dưới HOẶC trang bạn tạo cùng lần (=== PAGE ===).\n"
        f"\n# Trang ĐÃ CÓ (link grounded):\n{avail}\n"
        f"{pin_block}"
        f"\n# NGUỒN RAW (sự thật — đối chiếu / bổ sung):\n{raw_block}\n\n"
        f"# Trang wiki hiện tại: {note.title}\n{_clip(note.body)}\n\n"
        "TRẢ VỀ mỗi trang MỘT khối (KHÔNG frontmatter, KHÔNG lời dẫn):\n"
        "=== PAGE: <Tên trang> ===\n<body markdown có [[link]]>\n"
    )


def _consolidate_once(
    note: Note,
    raws: list[Note],
    pinned: list[str],
    existing_titles: list[str],
) -> list[tuple[str, str]]:
    from .. import llm

    return _parse_pages(
        llm.complete(
            _consolidate_prompt(note, raws, pinned, existing_titles), task="compile"
        ),
        note.title,
    )


def _consolidate_verified(
    note: Note,
    raws: list[Note],
    existing_titles: list[str],
    *,
    max_iter: int = 2,
    seed_pins: list[str] | None = None,
) -> tuple[list[tuple[str, str]], dict]:
    """WiCER consolidate: probe RAW → chấm trang → pin fact mất → làm lại (+ seed pin bền)."""
    pinned = _seed_pins(seed_pins)

    def synth(pins: list[str]) -> list[tuple[str, str]]:
        return _consolidate_once(note, raws, pins, existing_titles)

    src = _bundle_raw_notes(raws)
    if src is None:
        return synth(pinned), {"probe": None, "iters": 0, "pinned": pinned, "scores": [],
                               "skipped": "no_raw"}
    return _wicer_loop(synth, src, pinned, max_iter)


def consolidate_page(
    vault: str | Path, title: str, *, verify: bool | None = None,
) -> dict:
    """LLM DỌN + LÀM GIÀU 1 trang từ RAW → 1 trang mạch lạc, HOẶC TÁCH nhiều trang nhỏ.

    Luôn đối chiếu note RAW trong `sources=` (nếu resolve được). ``verify``:
    - ``None`` (mặc định): bật WiCER tự động khi có raw
    - ``True``/``False``: ép bật/tắt
    WiCER: probe→chấm→pin (kèm sổ pin bền `_meta/.fact_pins.json`)→recompile ≤2 vòng.
    """
    main_title = safe_title(title)
    page_file = wiki_dir(vault) / f"{main_title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]"}
    note = load_note(page_file)
    raws = load_raw_sources(vault, note.meta.get("sources") or [])
    if verify is None:
        verify = bool(raws)
    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    seed = get_fact_pins(vault, main_title)
    vinfo: dict | None = None
    try:
        if verify:
            pages, vinfo = _consolidate_verified(
                note, raws, existing_titles, seed_pins=seed,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, main_title, vinfo["pinned"])
        else:
            pages = _consolidate_once(note, raws, seed, existing_titles)
    except Exception as e:  # noqa: BLE001 — LLM lỗi → giữ nguyên trang, báo lỗi
        return {"error": str(e), "title": note.title}
    if not pages:
        return {"error": "LLM trả rỗng", "title": note.title}
    old_len = len(note.body)
    today = datetime.date.today().isoformat()
    batch = {safe_title(t) for t, _ in pages}
    link_ctx = build_link_sanitize_ctx(vault, extra_titles=batch)
    main_idx = next((i for i, (t, _) in enumerate(pages) if safe_title(t) == main_title), 0)
    written: list[str] = []
    new_len = old_len
    srcs = note.meta.get("sources") or []
    for i, (t, b) in enumerate(pages):
        ts = safe_title(t)
        if i == main_idx:
            body = sanitize_wikilinks(
                b, page_title=main_title,
                allowed=link_ctx.allowed | {main_title}, alias_map=link_ctx.alias_map,
            )
            meta = dict(note.meta)
            meta["updated"] = today
            save_note(Note(path=page_file, meta=meta, body=body))
            new_len = len(body)
            written.append(main_title)
        elif (wiki_dir(vault) / f"{ts}.md").exists():
            continue
        else:
            write_page(vault, ts, b, sources=srcs, page_type="concept", link_ctx=link_ctx)
            written.append(ts)
    rebuild_index(vault)
    vmsg = ""
    if vinfo and not vinfo.get("skipped"):
        vmsg = f", verify {vinfo['iters']} vòng pin {len(vinfo['pinned'])}"
    log_event(
        vault, "consolidate", note.title,
        f"→ {old_len}→{new_len} ký tự, {len(written)} trang (tách {len(written) - 1}"
        f", raw {len(raws)}{vmsg})",
    )
    out = {
        "title": note.title, "old_len": old_len, "new_len": new_len,
        "pages": written, "split": len(written) - 1, "action": "consolidated",
        "raw_sources": len(raws), "verify_enabled": verify,
    }
    if vinfo is not None:
        out["verify"] = vinfo
    return out


def bloated_pages(vault: str | Path, *, min_blocks: int = 2) -> list[tuple[str, int, int]]:
    """Trang LẶP: có ≥``min_blocks`` block '## Cập nhật' (di sản merge_page append). 0 LLM.
    Trả [(title, số_block, độ_dài)] sắp theo số block giảm dần."""
    out = [
        (p.title, p.body.count("## Cập nhật"), len(p.body))
        for p in iter_wiki_pages(vault)
    ]
    out = [x for x in out if x[1] >= min_blocks]
    out.sort(key=lambda x: (x[1], x[2]), reverse=True)
    return out


def thin_pages(
    vault: str | Path,
    *,
    max_ratio: float = 0.15,
    min_raw: int = 3000,
) -> list[tuple[str, int, int, float]]:
    """Trang có raw resolve được nhưng wiki ngắn bất thường vs raw (nghi mất fact). 0 LLM.

    Trả [(title, wiki_chars, raw_chars, ratio)] sắp ratio tăng dần.
    """
    out: list[tuple[str, int, int, float]] = []
    for p in iter_wiki_pages(vault):
        raws = load_raw_sources(vault, p.meta.get("sources") or [])
        if not raws:
            continue
        raw_len = sum(len(r.body) for r in raws)
        if raw_len < min_raw:
            continue
        ratio = len(p.body) / raw_len
        if ratio <= max_ratio:
            out.append((p.title, len(p.body), raw_len, round(ratio, 4)))
    out.sort(key=lambda x: (x[3], -x[2]))
    return out


def consolidate(
    vault: str | Path,
    *,
    apply: bool = False,
    cap: int = 0,
    min_blocks: int = 2,
    verify: bool | None = None,
) -> dict:
    """Gộp mọi trang bị LẶP → làm giàu từ raw (LLM). DRY-RUN mặc định.

    ``verify=None``: WiCER tự bật từng trang khi có raw (xem ``consolidate_page``).
    """
    bloated = bloated_pages(vault, min_blocks=min_blocks)
    if cap > 0:
        bloated = bloated[:cap]
    if not apply:
        return {"apply": False, "bloated": bloated, "count": len(bloated)}
    done, failed = [], []
    for title, _, _ in bloated:
        r = consolidate_page(vault, title, verify=verify)
        (failed if r.get("error") else done).append(r)
    return {"apply": True, "consolidated": done, "failed": failed, "count": len(done)}


def refresh_from_raw(
    vault: str | Path,
    *,
    apply: bool = False,
    cap: int = 20,
    max_ratio: float = 0.15,
    min_raw: int = 3000,
    titles: list[str] | None = None,
    verify: bool | None = None,
) -> dict:
    """Làm giàu lại trang wiki từ note RAW (WiCER khi có raw). Chữa nén quá đà.

    ``titles``: danh sách cụ thể; nếu None → lấy ``thin_pages`` theo ratio.
    """
    if titles:
        todo = [(t, 0, 0, 0.0) for t in titles]
    else:
        todo = thin_pages(vault, max_ratio=max_ratio, min_raw=min_raw)
        if cap > 0:
            todo = todo[:cap]
    if not apply:
        return {"apply": False, "thin": todo, "count": len(todo)}
    done, failed = [], []
    for title, *_ in todo:
        r = consolidate_page(vault, title, verify=verify)
        (failed if r.get("error") else done).append(r)
    return {"apply": True, "refreshed": done, "failed": failed, "count": len(done)}


def _extract_quantitative_blocks(raw_body: str, *, limit: int = 16000) -> str:
    """Trích đoạn có công thức/bảng/mật độ số cao từ raw (0 LLM) — vá mất fact định lượng."""
    kept: list[str] = []
    for block in re.split(r"\n\s*\n", raw_body):
        b = block.strip()
        if len(b) < 24:
            continue
        has_math = "$" in b or "\\[" in b or "\\begin{" in b
        has_table = b.count("|") >= 3 and ("---" in b or b.count("\n") >= 2)
        words = _content_words(b)
        nums = _NUM_RE.findall(b)
        dense = len(nums) >= 3 and (len(nums) / max(len(words), 1) >= 0.06)
        if has_math or has_table or dense:
            kept.append(b)
    return "\n\n".join(kept)[:limit]


def enrich_from_raw(vault: str | Path, title: str) -> dict:
    """0-LLM zero-loss: bổ sung công thức/số liệu/bảng từ RAW còn thiếu trên trang wiki.

    Không gọi LLM → chạy được khi hết quota. Dùng ``_novel_blocks`` (qua merge_page).
    """
    main_title = safe_title(title)
    page_file = wiki_dir(vault) / f"{main_title}.md"
    if not page_file.exists():
        return {"error": f"không có trang [[{title}]]", "title": title}
    note = load_note(page_file)
    raws = load_raw_sources(vault, note.meta.get("sources") or [])
    if not raws:
        return {"title": note.title, "action": "noop", "reason": "no_raw",
                "old_len": len(note.body), "new_len": len(note.body), "added": 0}
    per = max(2000, 16000 // max(len(raws), 1))
    addition = "\n\n".join(
        c for c in (_extract_quantitative_blocks(r.body, limit=per) for r in raws) if c.strip()
    )
    if not addition.strip():
        return {"title": note.title, "action": "noop", "reason": "no_quant",
                "old_len": len(note.body), "new_len": len(note.body), "added": 0}
    old_len = len(note.body)
    res = merge_page(
        vault, main_title,
        "## Bổ sung định lượng từ nguồn\n\n" + addition,
        sources=list(note.meta.get("sources") or []),
    )
    new_note = load_note(page_file)
    return {
        "title": note.title,
        "action": res.get("action", "updated"),
        "old_len": old_len,
        "new_len": len(new_note.body),
        "added": max(0, len(new_note.body) - old_len),
        "raw_sources": len(raws),
    }


def enrich_thin_pages(
    vault: str | Path,
    *,
    titles: list[str] | None = None,
    max_ratio: float = 0.2,
    min_raw: int = 2000,
    cap: int = 30,
) -> dict:
    """Chạy ``enrich_from_raw`` hàng loạt (0 LLM) — ưu tiên trang mỏng vs raw."""
    if titles:
        todo = titles
    else:
        todo = [t for t, *_ in thin_pages(vault, max_ratio=max_ratio, min_raw=min_raw)]
        if cap > 0:
            todo = todo[:cap]
    done, skipped = [], []
    for t in todo:
        r = enrich_from_raw(vault, t)
        if r.get("error") or r.get("action") == "noop" or r.get("added", 0) == 0:
            skipped.append(r)
        else:
            done.append(r)
    return {"enriched": done, "skipped": skipped, "count": len(done)}
