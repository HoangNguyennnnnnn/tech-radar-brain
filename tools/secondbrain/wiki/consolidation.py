"""Dọn trang phình/mỏng: gộp các khối cập nhật, làm giàu từ raw (LLM hoặc 0-LLM)."""

from __future__ import annotations

import datetime
import re
from pathlib import Path

from ..vault_io import Note, load_note, save_note
from .base import _clip, add_fact_pins, get_fact_pins, iter_wiki_pages, log_event, wiki_dir
from .ingestion import _parse_pages, _seed_pins, _wicer_loop
from .ledger import _bundle_raw_notes, load_raw_sources
from .memory import _append_related_link, merge_page
from .pages import (
    batch_index,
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


TABLES_SUFFIX = " — Bảng số liệu (nguồn)"
SOURCE_TABLES_TAG = "type/source-tables"  # trang dữ liệu chép nguyên văn: lint khái niệm miễn
_TABLES_MAX = 20_000                      # < MAX_PAGE_CHARS (25k): dư chỗ cho phần dẫn + link


def source_tables(raw_body: str) -> list[str]:
    """Bảng markdown trong note thô, KÈM chú thích 'Table N:' ngay trước/sau nếu có (0 LLM)."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw_body) if b.strip()]
    out: list[str] = []
    for i, b in enumerate(blocks):
        rows = [ln for ln in b.splitlines() if ln.lstrip().startswith("|")]
        if len(rows) < 3 or len(rows) < len(b.splitlines()) // 2:
            continue
        cap = next((c for c in (blocks[i - 1] if i else "", blocks[i + 1] if i + 1 < len(blocks)
                                else "") if re.match(r"(?i)(table|bảng)\s*\d", c)), "")
        out.append((f"**{' '.join(cap.split())[:400]}**\n\n" if cap else "") + "\n".join(rows))
    return out


def attach_source_tables(vault: str | Path, anchor: str, source_slug: str) -> dict | None:
    """Bảng của nguồn mà các trang CHƯA giữ số → chép NGUYÊN VĂN vào trang con
    '<anchor> — Bảng số liệu (nguồn)' (0 LLM), nối 2 chiều với trang chính.

    Vì sao: LLM trích fact nén cả bảng thành vài câu — Mem0 chỉ 22%, A-MEM 7% số đo của nguồn vào
    được wiki (2026-12-05). Bảng nhiều hàng nên trích bằng CHƯƠNG TRÌNH, không qua LLM (WASP 2026).
    Idempotent: chỉ tính trên các trang KHÁC trang bảng; trang bảng được viết lại trọn mỗi lần.
    Bảng nào ≥60% số đã có trên trang khác (narrative đã giữ) → bỏ, mỗi ý ở MỘT trang.
    """
    from ..facts import _metric_nums
    from .ledger import _resolve_source_cite, cite_slug

    raw_path = _resolve_source_cite(vault, source_slug)
    if raw_path is None:
        return None
    raw = load_note(raw_path)
    slug = cite_slug(source_slug)

    def owner_ok(t: str) -> bool:                # trang bảng chưa có, hoặc đúng của nguồn NÀY
        f = wiki_dir(vault) / f"{t}.md"
        return not f.exists() or {cite_slug(str(s)) for s in
                                  load_note(f).meta.get("sources") or []} == {slug}

    # Nhiều paper có chung 1 trang chính (UniNav + SV-WAM → 'World-Action Models'): tên theo trang
    # chính đã thuộc nguồn KHÁC → dùng tên ngắn của paper (H1 trước ':'); vẫn trùng → bỏ, KHÔNG
    # ghi đè bảng của paper khác (2026-12-06: bảng SV-WAM từng đè mất bảng UniNav).
    h1 = re.search(r"(?m)^#\s+(.+)$", raw.body)
    short = re.split(r":| — ", h1.group(1))[0].strip()[:60] if h1 else ""
    title = next((t for t in (safe_title(anchor + TABLES_SUFFIX),
                              safe_title(short + TABLES_SUFFIX) if short else "") if t and
                  owner_ok(t)), "")
    if not title:
        return {"pages": [], "tables": 0, "skipped": "title_taken"}
    others = "\n".join(
        p.body for p in iter_wiki_pages(vault)
        if p.title != title and not p.title.startswith(title)
        and any(cite_slug(str(s)) == slug for s in p.meta.get("sources") or []))
    have = _metric_nums(others)
    keep = []
    for t in source_tables(raw.body):
        nums = _metric_nums(t)
        if nums and len(nums & have) / len(nums) < 0.6:
            keep.append(t)
    if not keep:
        return None
    parts, cur = [], ""
    for t in keep:                                   # >20k ký tự → tách trang (2), (3)…
        if cur and len(cur) + len(t) > _TABLES_MAX:
            parts.append(cur)
            cur = ""
        cur += ("\n\n" if cur else "") + t[:_TABLES_MAX]
    parts.append(cur)
    written = []
    for i, body in enumerate(parts, 1):
        t = title if i == 1 else safe_title(f"{title} ({i})")
        intro = (f"Bảng số liệu chép **nguyên văn** từ nguồn của [[{anchor}]] (0 LLM — không qua "
                 "tóm tắt, không mất số). Diễn giải nằm ở trang chính.\n\n")
        res = write_page(vault, t, intro + body, sources=[slug], page_type="concept")
        if res.get("action") != "rejected":
            note = load_note(Path(res["page"]))
            note.meta["summary"] = f"Bảng số liệu nguyên văn từ nguồn của {anchor}."
            note.meta["aliases"] = []                # quy ước: [] = đã rà, không có tên khác thật
            note.meta["tags"] = list(dict.fromkeys([*(note.meta.get("tags") or []),
                                                    SOURCE_TABLES_TAG]))
            save_note(note)
            _append_related_link(vault, anchor, t)
            written.append(t)
    return {"pages": written, "tables": len(keep)}


def source_coverage(vault: str | Path, source_slug: str) -> dict:
    """Độ phủ 0-LLM của nguồn thô `source_slug` trên CÁC TRANG đang trích nó.

    Vì sao: đường agent (`wiki_save` qua MCP) trước đây không kiểm gì — Gemini 3.1 Pro gói nguyên
    paper PagedAttention (65 KB, 31 mục) vào 1 trang 4 KB, giữ 4/99 số liệu và 0/63 công thức mà
    server vẫn báo OK. Đo theo thứ HAY RỤNG nhất (số metric + công thức trong khối định lượng của
    nguồn), so với thân các trang có `sources` chứa slug này.

    Trả {pages, suggested_min_pages, numbers: (phủ, tổng), formulas: (phủ, tổng), missing_numbers,
    thin}: `thin=True` ⇒ nên bổ sung (`sb wiki enrich`, 0-LLM) hoặc TÁCH thêm trang.
    """
    from ..facts import _metric_nums
    from .ledger import _resolve_source_cite, cite_slug

    raw_path = _resolve_source_cite(vault, source_slug)
    if raw_path is None:
        return {"error": f"không thấy nguồn {source_slug!r}"}
    raw = load_note(raw_path)
    quant = _extract_quantitative_blocks(raw.body, limit=200_000)
    # So theo SLUG: agent gửi '00_Inbox/x.md' còn `sources` trên trang đã chuẩn hoá thành 'x'
    # (và trang cũ có thể còn '[[x|nhãn]]') → so chuỗi thô là hụt hết, báo oan 0% độ phủ.
    slug = cite_slug(source_slug)
    cited = [p for p in iter_wiki_pages(vault)
             if any(cite_slug(str(s)) == slug for s in (p.meta.get("sources") or []))]
    ptxt = "\n".join(p.body for p in cited)
    # Chỉ đếm thứ CÓ NGHĨA: bỏ dòng tham chiếu (DOI/arXiv/URL) khỏi số liệu, và chỉ coi là "công
    # thức" khi có dấu '=' hoặc dài ≥12 ký tự — đếm mọi `$…$` thì ký hiệu lẻ ($B$, $k$) làm tỉ lệ
    # luôn trông thảm hại và cảnh báo mất giá trị.
    quant_clean = _strip_citations(quant)
    s_nums, p_nums = _metric_nums(quant_clean), _metric_nums(ptxt)
    s_form, p_form = _math_set(quant_clean), _math_set(ptxt)
    words = len(raw.body.split())
    min_pages = suggested_min_pages(raw.body)
    num_hit, form_hit = len(s_nums & p_nums), _math_covered(s_form, p_form)
    # SỐ CHỐT = số trong ABSTRACT: ít, và là chỗ paper tự nêu kết quả chính ("2-4× throughput",
    # "28.4x", "3.2x"). Tỉ lệ trên TOÀN VĂN không dùng được làm thước "đủ" — mẫu số là mọi ô bảng
    # của paper 60 KB, trang wiki nào cũng chỉ ~5% và cảnh báo mất nghĩa (đo thật trên 3 paper).
    # Bỏ MÃ ĐỊNH DANH dạng arXiv (2405.14831) khỏi "số chốt": nó không phải kết quả nào cả, mà
    # header note thô luôn có → đo thật: chính nó làm paper HippoRAG bị gắn cờ MỎNG oan dù đã có
    # 20 trang biên dịch, còn cờ thật (thiếu số liệu) thì chìm trong cờ oan đó.
    head_nums = {n for n in _metric_nums(_strip_citations(_abstract(raw.body)))
                 if not _ARXIV_ID_RE.fullmatch(n)}
    head_miss = sorted(head_nums - p_nums)
    thin = bool(head_miss
                or (len(s_form) >= 3 and form_hit == 0)
                or len(ptxt) < 0.05 * len(raw.body))
    # CHƯA TÁCH ĐỦ: nguồn đồ sộ mà chỉ có 1–2 trang. Khác `thin` (thiếu số chốt/công thức) — trang
    # có thể đúng và đủ số chốt abstract mà vẫn chỉ là bản lược 1 trang cho paper 50 KB. Đo thật:
    # paper AWQ 7.434 từ chỉ có 1 trang, phủ 18/323 số + 5/37 công thức, nhưng `thin=False` nên
    # server im lặng — chính là kiểu "nông mà không rỗng" cần nhắc agent tách tiếp.
    under_split = bool(words >= 2_000 and len(cited) * 2 < min_pages)
    return {
        "source": source_slug, "raw_words": words, "under_split": under_split,
        "pages": [p.title for p in cited], "suggested_min_pages": min_pages,
        "numbers": [num_hit, len(s_nums)], "formulas": [form_hit, len(s_form)],
        "headline_numbers": [len(head_nums) - len(head_miss), len(head_nums)],
        "missing_headline": head_miss[:10],
        "missing_facts": _missing_quant_lines(quant, s_nums - p_nums, s_form - p_form),
        "thin": thin,
    }


_ARXIV_ID_RE = re.compile(r"\d{4}\.\d{4,5}")   # 2405.14831 = ID paper, không phải số liệu
_REF_NOISE = ("doi", "arxiv:", "http", "isbn", "pp.", "proceedings")
# Nhận $inline$, $$display$$ VÀ \[display\] / \(inline\) nhiều dòng — trang wiki viết công thức
# display bằng `\[…\]` (prompt biên dịch yêu cầu vậy) nên chỉ bắt `$` thì công thức có trên trang
# vẫn bị tính là MẤT (A-MEM 2026-12-05: 5 công thức truy xuất 'thiếu' dù trang có đủ).
_MATH_ANY = re.compile(r"\$\$?[^$\n]+\$\$?|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)")
_CITE = re.compile(r"https?://\S+|\bdoi:\S+|\b[A-Z][\w-]+ et al\.|\((?:19|20)\d{2}[a-z]?\)")


def _abstract(body: str) -> str:
    """Phần Abstract của note thô do `capture` ghi (`## Abstract` → heading kế). Rỗng → 1.200 ký
    tự đầu (note không phải paper vẫn nêu ý chính ở đầu)."""
    m = re.search(r"^#+\s*Abstract\s*$", body, re.M)
    if not m:
        return body[:1200]
    nxt = re.search(r"^#+\s+\S", body[m.end():], re.M)
    return body[m.end(): m.end() + (nxt.start() if nxt else 2500)]


_MATH_NOISE = re.compile(
    r"\\[\s,;!]|\\quad|\\qquad|\\left|\\right|\\mathbf|\\mathit|\s+")   # `\ ` trước rồi mới \s+


def _norm_math(formula: str) -> str:
    """Công thức về dạng so sánh được: bỏ khoảng trắng + lệnh giãn cách LaTeX + dấu câu cuối.

    So chuỗi y nguyên là quá giòn: nguồn viết `…,\\ o_{i}=…` còn trang viết `$$…\\quad o_i=…$$`
    → cùng công thức mà báo 'mất' (đo thật trên trang PagedAttention tôi tự viết).
    Bỏ dấu bao `\\[ \\]`/`\\( \\)`; `x_{i}` ≡ `x_i` (cùng nghĩa, LLM viết lúc có lúc không)."""
    f = re.sub(r"^\\[\[(]|\\[\])]$", "", formula.strip("$ \n")).strip()
    f = re.sub(r"([_^])\{(\w)\}", r"\1\2", f)
    return _MATH_NOISE.sub("", f).rstrip(",.;").lower()


def _math_set(text: str) -> set[str]:
    """Công thức CÓ NGHĨA trong text (bỏ ký hiệu lẻ như $B$, $k$) ở dạng đã chuẩn hoá."""
    return {n for f in _MATH_ANY.findall(text)
            if (n := _norm_math(f)) and ("=" in n or len(n) >= 12)}


def _math_covered(src: set[str], page: set[str]) -> int:
    """Đếm công thức nguồn có trên trang: khớp CHỨA-NHAU (trang có thể tách/ghép công thức)."""
    return sum(1 for s in src if any(s in p or p in s for p in page))


def _strip_citations(text: str) -> str:
    """Bỏ TRÍCH DẪN (URL, doi, 'Han et al.', năm trong ngoặc) nhưng GIỮ phần còn lại của dòng.

    Lọc theo DÒNG là sai: abstract sau khi bóc HTML là MỘT dòng dài, hễ trong đó có link GitHub là
    mất sạch số liệu (đo thật: abstract PagedAttention/MiniMax về 0 số → cảnh báo thành mù)."""
    return _CITE.sub(" ", text)


def _missing_quant_lines(quant: str, miss_nums: set[str], miss_forms: set[str],
                         *, cap: int = 8) -> list[str]:
    """Dòng ĐỊNH LƯỢNG của nguồn chứa số/công thức chưa có trên trang — nói ĐƯỢC cái gì còn thiếu.

    Liệt kê số trần vô dụng (agent nhận '10.1145' thì biết làm gì?): DOI/arXiv-id/số trang trích
    dẫn bị loại, phần còn lại trả nguyên văn dòng để agent chép đúng số vào trang.
    """
    out: list[str] = []
    for line in quant.splitlines():
        s = " ".join(line.split())
        low = s.lower()
        if len(s) < 24 or any(n in low for n in _REF_NOISE):
            continue
        from ..facts import _metric_nums

        if (_metric_nums(s) & miss_nums) or _math_covered(_math_set(s) & miss_forms, miss_forms):
            out.append(s[:180])
        if len(out) >= cap:
            break
    return out


def suggested_min_pages(content: str) -> int:
    """Số trang TỐI THIỂU nên phân rã từ 1 nguồn (0 LLM, theo độ dài + số mục).

    Thực tế vault (HippoRAG→15, WiCER→15, MRL→8, RAGAS→2) + concept-level granularity: <200 từ →1;
    200–600 →2; 600–2000 (hoặc ≥3 heading) →3; 2000–5000 →5; >5000 →8.
    """
    words = len(content.split())
    outline = [ln for ln in content.splitlines() if ln.lstrip().startswith("#")]
    if words > 5000:
        return 8
    if words > 2000:
        return 5
    if words > 600 or len(outline) >= 3:
        return 3
    return 2 if words > 200 else 1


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
    # Khối đã nằm ở trang KHÁC (nhiều trang cùng trích 1 nguồn) → không dán lại: mỗi ý ở MỘT trang.
    from .memory import drop_owned_elsewhere

    addition = drop_owned_elsewhere(vault, main_title, addition)
    if not addition.strip():
        return {"title": note.title, "action": "noop", "reason": "owned_elsewhere",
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


@batch_index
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
