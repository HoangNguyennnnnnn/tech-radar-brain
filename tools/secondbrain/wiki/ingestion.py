"""Ingest: nguồn raw → LLM biên dịch (WiCER probe/pin/recompile) → trang wiki + ledger."""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import IGNORED_DIRS, Note, inbox_files, load_note
from .base import (
    _clip,
    add_fact_pins,
    get_fact_pins,
    iter_wiki_pages,
    log_event,
    wiki_dir,
)
from .ledger import (
    _ledger_key,
    _resolve_in_vault,
    _src_hash,
    cite_slug,
    is_source_ingested,
    mark_source_ingested,
)
from .memory import evolve_neighbors, merge_page, resolve_action
from .pages import (
    _normalize_wikilinks,
    _strip_leading_frontmatter,
    batch_index,
    build_link_sanitize_ctx,
    clean_wiki_artifacts,
    pages_with_facts_dump,
    rebuild_index,
    safe_title,
    sanitize_latex_math,
    strip_ingest_artifacts,
    write_page,
)

# ── WiCER + phân rã đa-trang: 1 nguồn → NHIỀU trang wiki liên kết (đúng LLM-Wiki) ──
# Karpathy: "a single source might touch 10-15 wiki pages". Huerta "WiCER" (arXiv
# 2605.07068): blind compile mất 53–60% fact; probe→pin→recompile phục hồi ~80%.

_PAGE_RE = re.compile(r"^===\s*PAGE:\s*(.+?)\s*===\s*$", re.MULTILINE)


def _compile_prompt(
    src: Note, existing_titles: list[str], pinned: list[str],
    constraints: list[str] | None = None,
) -> str:
    """Phân rã 1 nguồn → nhiều trang wiki liên kết chéo; link grounded tới trang đã có.

    `constraints`: luật từ Error Book (lỗi lặp trước) → nhét vào prompt để LLM tránh lặp
    (constraint injection, evolvability — LLM-Wiki SOTA arXiv 2605.25480).
    """
    avail = ", ".join(f"[[{t}]]" for t in sorted(existing_titles)) or "(chưa có trang nào)"
    pin_block = ""
    if pinned:
        pin_block = (
            "\n# BẮT BUỘC giữ các fact sau (nguồn có, đừng bỏ sót):\n"
            + "\n".join(f"- {f}" for f in pinned) + "\n"
        )
    con_block = ""
    if constraints:
        con_block = (
            "\n# LUẬT TRÁNH LỖI (rút từ lỗi đã gặp — TUÂN THỦ nghiêm):\n"
            + "\n".join(f"- {c}" for c in constraints) + "\n"
        )
    return (
        "Bạn là người bảo trì wiki theo pattern LLM-Wiki (Karpathy). Đọc NGUỒN và PHÂN RÃ "
        "thành 1 HOẶC NHIỀU trang wiki liên kết chéo:\n"
        "- 1 trang concept CHÍNH (Anchor — chủ đề bao quát của nguồn).\n"
        "- Trang RIÊNG (Sub-concept) cho mỗi khái niệm con ĐÁT TIÊU CHÍ TÁCH:\n"
        "  (a) Reusability: nguồn KHÁC có thể nhắc? (b) Named: tên riêng method/dataset/tool?\n"
        "  (c) ≥300 từ nội dung? (d) Scope tổng quát? — scoring ≥3/4 → tách.\n"
        "- Trang Entity cho dataset/tool/org có tên riêng + URL.\n"
        "- KHÔNG tách theo SECTION — tách theo CONCEPT. "
        "KHÔNG tạo 1 trang cho mỗi claim/statement (orphan hell).\n"
        "- Concept chỉ có 1 nguồn (này) nói → GIỮ trong anchor; tách khi có nguồn thứ 2.\n"
        "- Diễn giải tiếng Việt, giữ thuật ngữ tiếng Anh; TÍCH HỢP không chép; gắn cờ "
        "'> ⚠️ Mâu thuẫn:' nếu trái claim cũ.\n"
        "- GIỮ NGUYÊN VĂN thông tin ĐỊNH LƯỢNG: công thức (LaTeX $...$, $$...$$, \\[...\\]), "
        "số liệu benchmark, bảng — chép ĐÚNG số/ký hiệu, KHÔNG lược công thức.\n"
        "- CẤM header `## Facts`, `## Narrative` — tích hợp fact vào prose tiếng Việt.\n"
        "- Nối các trang bằng [[Tên trang]] CHỈ khi đích có trong danh sách ĐÃ CÓ bên dưới "
        "HOẶC là trang bạn tạo cùng lần (các khối === PAGE ===). "
        "KHÔNG bọc tên trang đang viết thành [[link]] (self-link). "
        "KHÔNG [[link]] cụm từ chung / phần cứng / hành động (vd 'local SSDs', 'logging') "
        "nếu chưa có trang — viết chữ thường.\n"
        f"\n# Trang ĐÃ CÓ (chỉ dùng đúng tên này khi link trang cũ):\n{avail}\n"
        f"{pin_block}{con_block}"
        f"\n# NGUỒN: {src.title}\n{_clip(src.body)}\n\n"
        "TRẢ VỀ đúng format, mỗi trang một khối (KHÔNG frontmatter, KHÔNG thêm gì ngoài khối):\n"
        "=== PAGE: <Tên trang> ===\n<body markdown có [[link]]>\n"
    )


def _parse_pages(raw: str, fallback_title: str) -> list[tuple[str, str]]:
    """Tách output → [(title, body)]. Không theo format → coi cả output là 1 trang (fallback)."""
    raw = _strip_leading_frontmatter(raw.strip())
    parts = _PAGE_RE.split(raw)
    pages: list[tuple[str, str]] = []
    for i in range(1, len(parts), 2):
        title = safe_title(parts[i].strip())
        raw_body = _strip_leading_frontmatter(parts[i + 1].strip())
        body = strip_ingest_artifacts(
            sanitize_latex_math(_normalize_wikilinks(raw_body))
        )
        if title and body:
            pages.append((title, body))
    if not pages and raw:
        pages = [(safe_title(fallback_title), _normalize_wikilinks(raw))]
    return pages


def _synthesize(
    src: Note, existing_titles: list[str], pinned: list[str], fallback: str,
    constraints: list[str] | None = None,
) -> list[tuple[str, str]]:
    from .. import llm

    return _parse_pages(
        llm.complete(
            _compile_prompt(src, existing_titles, pinned, constraints), task="compile"
        ),
        fallback,
    )


def _synthesize_from_facts(
    facts: list[dict], existing_titles: list[str], pinned: list[str], fallback: str,
    constraints: list[str] | None = None,
) -> list[tuple[str, str]]:
    """Phase 2: compile wiki từ fact list (context gọn, không nhét raw 48k). Nguồn nhiều fact
    (≥ `facts.RECURSIVE_MIN_FACTS`) → biên dịch ĐỆ QUY (dàn trang + mỗi trang một lời gọi con);
    dàn trang hỏng → rơi về một lời gọi như cũ."""
    from .. import facts as facts_mod
    from .. import llm

    facts = facts_mod.substantive(facts) or facts      # bỏ trích dẫn/tài trợ (0 LLM)
    pinned = [p for p in pinned if not facts_mod.is_reference_fact({"fact": p})]
    if not facts:
        return []
    if len(facts) >= facts_mod.RECURSIVE_MIN_FACTS:
        pages = _synthesize_recursive(facts, existing_titles, pinned, constraints)
        if pages:
            return pages
    return _parse_pages(
        llm.complete(
            facts_mod.compile_prompt_from_facts(
                facts, existing_titles, pinned, constraints
            ),
            task="compile",
        ),
        fallback,
    )


def _synthesize_recursive(
    facts: list[dict], existing_titles: list[str], pinned: list[str],
    constraints: list[str] | None = None,
) -> list[tuple[str, str]]:
    """RLM (arXiv 2512.24601): lời gọi 1 lập dàn trang (gán fact → trang), rồi MỖI trang một lời
    gọi con chỉ với fact của nó → không trang nào bị nén chung với cả nguồn. Fact PIN của WiCER đi
    cùng danh sách fact để được gán như mọi fact khác. Trả [] nếu dàn trang không dùng được.

    Lời gọi con chạy SONG SONG (`_SUBCALL_WORKERS` luồng, thứ tự trang giữ theo dàn trang): A/B
    tuần tự 2026-12-02 chậm 4–18× so với một lời gọi (paper RLM cũng ghi gọi chặn là nút chậm
    chính). ponytail: 4 luồng vừa trần RPM free-tier Gemini; key trả phí thì nâng lên."""
    from concurrent.futures import ThreadPoolExecutor

    from .. import facts as facts_mod
    from .. import llm

    allf = [*facts, *({"entity": "", "fact": p, "category": "pin"} for p in pinned if p)]
    plan = facts_mod.parse_plan(
        llm.complete(facts_mod.plan_prompt(allf, existing_titles, constraints), task="compile"),
        len(allf),
    )
    titles = [safe_title(p["title"]) for p in plan]

    def write(item: tuple[dict, str]) -> tuple[str, str]:
        spec, title = item
        raw = llm.complete(facts_mod.compile_page_prompt(
            title, spec["role"], [allf[i - 1] for i in spec["facts"]],
            [t for t in titles if t != title], existing_titles, constraints,
        ), task="compile")
        return title, "\n\n".join(b for _, b in _parse_pages(raw, title))

    if not plan:
        return []
    with ThreadPoolExecutor(max_workers=min(_SUBCALL_WORKERS, len(plan))) as ex:
        done = list(ex.map(write, zip(plan, titles, strict=False)))
    return [(t, b) for t, b in done if b.strip()]


_SUBCALL_WORKERS = 4


def _facts_as_src_note(facts: list[dict], title: str = "extracted-facts") -> Note:
    from .. import facts as facts_mod

    return Note(
        path=Path(f"{title}.md"),
        meta={},
        body=facts_mod.facts_to_note_body(facts),
    )


def _probe_question(src: Note) -> str:
    from .. import llm

    p = (
        "Sinh 1 câu hỏi kiểm tra (probe) NGẮN, nhắm vào MỘT fact quan trọng/cụ thể trong nguồn "
        "(số liệu, tên, quan hệ, kết luận). Trả về DUY NHẤT câu hỏi.\n\n"
        f"# Nguồn: {src.title}\n{_clip(src.body)}"
    )
    out = llm.complete(p, task="cheap").strip()
    lines = out.splitlines()
    return (lines[0] if lines else "Nội dung chính của trang là gì?")[:200]


def _judge_answerable(page_body: str, question: str, *, on_parse_fail: int = 5) -> int:
    """Chấm 1–5 mức ĐỦ-thông-tin. `on_parse_fail`: điểm khi LLM trả rác (không có chữ số).
    Mặc định 5 hợp WiCER (khỏi lặp re-synth vô ích); multihop truyền 1 để KHÔNG dừng traverse
    sớm khi câu trả lời LLM bị hỏng (patience/budget vẫn chặn lặp vô hạn)."""
    from .. import llm

    p = (
        "Chấm điểm 1–5: trang wiki dưới đây có ĐỦ thông tin để trả lời câu hỏi không "
        "(1=hoàn toàn không, 5=đầy đủ)? Trả về DUY NHẤT một chữ số.\n\n"
        f"# Câu hỏi\n{question}\n\n# Trang wiki\n{_clip(page_body)}\n"
    )
    m = re.search(r"[1-5]", llm.complete(p, task="cheap"))
    return int(m.group()) if m else on_parse_fail


def _diagnose_lost(src: Note, page_body: str, question: str) -> list[str]:
    from .. import llm

    p = (
        "Trang wiki thiếu thông tin để trả lời câu hỏi. Fact nào bị thiếu (có trong nguồn nhưng "
        "vắng ở trang)? Liệt kê tối đa 3 fact, mỗi fact 1 dòng bắt đầu '- '.\n\n"
        f"# Câu hỏi\n{question}\n\n# Nguồn\n{_clip(src.body)}\n\n"
        f"# Trang wiki\n{_clip(page_body)}"
    )
    out = llm.complete(p, task="cheap")
    return [ln.strip()[1:].strip() for ln in out.splitlines() if ln.strip().startswith("-")][:3]


def _synthesize_verified(
    src: Note, existing_titles: list[str], fallback: str, max_iter: int = 2,
    constraints: list[str] | None = None,
    seed_pins: list[str] | None = None,
    facts: list[dict] | None = None,
) -> tuple[list[tuple[str, str]], dict]:
    """WiCER: probe→chấm→pin→recompile. Có ``facts`` → Phase-2 compile từ fact list."""
    if facts:
        probe_src = _facts_as_src_note(facts, src.title)

        def synth(pins: list[str]) -> list[tuple[str, str]]:
            return _synthesize_from_facts(facts, existing_titles, pins, fallback, constraints)
    else:
        probe_src = src

        def synth(pins: list[str]) -> list[tuple[str, str]]:
            return _synthesize(src, existing_titles, pins, fallback, constraints)

    pages, info = _wicer_loop(synth, probe_src, _seed_pins(seed_pins), max_iter)
    return pages, {**info, "two_phase": bool(facts), "n_facts": len(facts or [])}


def _seed_pins(seed_pins: list[str] | None) -> list[str]:
    """Pin bền từ lần trước (bỏ rỗng, bỏ trùng, giữ thứ tự)."""
    return list(dict.fromkeys(s for s in (str(f).strip() for f in seed_pins or []) if s))


def _wicer_loop(
    synth: Callable[[list[str]], list[tuple[str, str]]], probe_src: Note, pinned: list[str],
    max_iter: int,
) -> tuple[list[tuple[str, str]], dict]:
    """Vòng WiCER dùng chung (ingest + consolidate): synth → hỏi thử từ nguồn → chấm trang →
    chưa đủ (<3) thì liệt kê fact bị mất → PIN vào prompt → synth lại (≤ `max_iter` vòng)."""
    pages = synth(pinned)
    probe = _probe_question(probe_src)
    iters, scores = 0, []
    for _ in range(max_iter):
        combined = "\n\n".join(b for _, b in pages)
        score = _w._judge_answerable(combined, probe)
        scores.append(score)
        if score >= 3:
            break
        lost = _diagnose_lost(probe_src, combined, probe)
        if not lost:
            break
        pinned.extend(f for f in lost if f not in pinned)
        pages = synth(pinned)
        iters += 1
    return pages, {"probe": probe, "iters": iters, "pinned": pinned, "scores": scores}


_WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)((?:#[^\]|]*)?(?:\|[^\]]*)?)\]\]")


def _retarget_links(body: str, remap: dict[str, str]) -> str:
    """[[cũ]] / [[cũ|nhãn]] / [[cũ#mục]] → [[mới|…]] theo `remap` (khoá là safe_title)."""
    def sub(m: re.Match) -> str:
        name, rest = m.group(1).strip(), m.group(2) or ""
        new = remap.get(safe_title(name))
        if not new:
            return m.group(0)
        return f"[[{new}{rest if '|' in rest else rest + '|' + name}]]"

    return _WIKILINK_RE.sub(sub, body)


def _write_pages_evolving(
    vault: str | Path, pages: list[tuple[str, str]], src_link: str, *,
    replace: bool = False, integrate: bool = False,
) -> list[dict]:
    """Ghi nhiều trang theo ngữ nghĩa Mem0 + tự nối A-MEM.

    - Trang CHƯA có → ADD (write_page).
    - ``replace=True`` (re-ingest/recompile): GHI ĐÈ thân trang, giữ sources đã có.
    - Trang đã có & nguồn này ĐÃ đóng góp (src_link trong sources) → ghi đè lại trang của chính
      nguồn (re-ingest nguồn đã sửa, không nhân đôi).
    - Trang đã có nhưng từ nguồn KHÁC → MERGE (tích luỹ, không mất fact cũ).
    - ``integrate=True``: trang đã có KHÔNG bị ghi đè bằng bản biên dịch mới — được SỬA TẠI CHỖ
      (LLM đưa ý mới vào đúng mục, qua `rewrite_guard`; chuẩn OKF), cổng chặn thì lùi về nối
      thêm. Dùng khi vá trang cũ đã được sửa/bổ sung sau lần nạp.
    Sau khi ghi xong tất cả → evolve_neighbors mỗi trang (graph tự dày lên).
    """
    written: list[dict] = []
    batch = {safe_title(t) for t, _ in pages}
    # Trang dự kiến bị GỘP vào trang có sẵn KHÁC TÊN (khớp alias/mờ) → link [[tên dự kiến]] ở các
    # trang cùng đợt thành gãy (vá HippoRAG 2026-12-02: [[HippoRAG]] trong khi anchor gộp vào
    # 'Hippocampus (HippoRAG)'). Đổi link sang đích THẬT trước khi ghi, giữ chữ hiển thị.
    remap = {}
    for t, _ in pages:
        tgt = resolve_action(vault, t)["target"]
        if tgt != safe_title(t):
            remap[safe_title(t)] = tgt
    if remap:
        pages = [(t, _retarget_links(b, remap)) for t, b in pages]
        batch |= set(remap.values())
    link_ctx = build_link_sanitize_ctx(vault, extra_titles=batch)
    for t, b in pages:
        decision = resolve_action(vault, t, body=b)
        target = decision["target"]
        pf = wiki_dir(vault) / f"{target}.md"
        if decision["action"] == "noop":
            res = {"page": str(pf), "action": "noop", "title": target}
        elif integrate and pf.exists():
            res = merge_page(vault, target, b, sources=[src_link], link_ctx=link_ctx,
                             integrate=True)
        elif replace and pf.exists():
            ex = load_note(pf)
            ex_srcs = list(dict.fromkeys((ex.meta.get("sources") or []) + [src_link]))
            res = write_page(
                vault, target, b, sources=ex_srcs,
                page_type=str(ex.meta.get("type", "concept")),
                status=str(ex.meta.get("status", "draft")),
                aliases=ex.meta.get("aliases"),
                link_ctx=link_ctx,
            )
        elif decision["action"] == "update" and pf.exists():
            ex = load_note(pf)
            ex_srcs = ex.meta.get("sources") or []
            # So theo SLUG: trang cũ có thể còn ghi `[[slug|nhãn]]` (quy ước trước 2026-09-20).
            if {cite_slug(s) for s in ex_srcs} == {cite_slug(src_link)}:
                # Re-ingest đúng một nguồn đã tạo trang này: được replace bản tổng hợp của nguồn đó.
                res = write_page(
                    vault, target, b, sources=ex_srcs,
                    page_type=str(ex.meta.get("type", "concept")),
                    link_ctx=link_ctx,
                )
            else:
                # Nguồn KHÁC chạm trang đã có → SỬA TẠI CHỖ (OKF), không nối '## Cập nhật'.
                res = merge_page(vault, target, b, sources=[src_link], link_ctx=link_ctx,
                                 integrate=True)
        else:
            res = write_page(
                vault, t, b, sources=[src_link], page_type="concept", link_ctx=link_ctx,
            )
        written.append(res)
    for w in written:
        w["auto_linked"] = [] if w["action"] == "noop" else evolve_neighbors(vault, w["title"])
    return written


def ingest(
    vault: str | Path, source: str | Path, *,
    page_title: str | None = None, force: bool = False, verify: bool = True,
    two_phase: bool | None = None,
) -> dict:
    """Đọc 1 nguồn raw → (2-phase: extract facts → compile) → trang wiki + index + log.

    ``two_phase``: None/True = luôn extract-facts→compile; False = 1-shot từ raw.
    ``verify=True`` (mặc định): WiCER probe→pin→recompile. Không trần cắt nguồn.
    """
    from .. import facts as facts_mod

    # Resolve như is_source_ingested/mark_source_ingested: chịu abs, vault-relative (00_Inbox/x.md
    # từ web capture) HOẶC repo-relative (vault/00_Inbox/x.md). Trước đây load_note(source) thô →
    # path vault-relative mở theo CWD worker (repo root) → [Errno 2] ngay sau khi capture OK.
    src_path = _resolve_in_vault(vault, source)
    if not Path(src_path).exists():
        return {"action": "failed", "error": f"không thấy nguồn: {source}", "source": str(source)}
    src = load_note(src_path)
    fallback = safe_title(page_title or src.title.replace("_", " "))

    h = _src_hash(src)
    if not force and is_source_ingested(vault, src.path, content_hash=h):
        return {"action": "skipped", "source": src.title, "pages": []}

    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    # Error Book: nhét luật (lỗi lặp trước) vào compile prompt → LLM tránh lặp (evolvability).
    from .. import errorbook

    try:
        constraints = errorbook.select_constraints(vault, f"{src.title}\n{src.body[:2000]}")
    except Exception:  # noqa: BLE001 — sổ lỗi hỏng/thiếu → bỏ qua, không chặn ingest
        constraints = []
    vinfo: dict | None = None
    pin_key = _ledger_key(vault, src.path)

    # Phase 1: extract facts (chunk). Mặc định luôn 2-phase (không ngưỡng độ dài).
    use_2p = True if two_phase is None else two_phase
    extracted: list[dict] = []
    failed: list[int] = []
    if use_2p:
        try:
            extracted = facts_mod.extract_facts(
                src.body, source_id=_ledger_key(vault, src.path),
                source_title=src.title.replace("_", " "), failed=failed,
            )
            if extracted:
                facts_mod.save_source_facts(Path(vault), pin_key, extracted)
        except Exception:  # noqa: BLE001 — extract lỗi → fallback 1-shot
            extracted = []

    try:
        seed = get_fact_pins(vault, pin_key)
        if verify:
            pages, vinfo = _synthesize_verified(
                src, existing_titles, fallback, constraints=constraints,
                seed_pins=seed, facts=extracted or None,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, pin_key, vinfo["pinned"])
        elif extracted:
            pages = _synthesize_from_facts(
                extracted, existing_titles, seed, fallback, constraints
            )
        else:
            pages = _synthesize(src, existing_titles, seed, fallback, constraints)
    except Exception as e:  # noqa: BLE001
        return {"action": "failed", "error": str(e), "source": src.title}
    if not pages:
        return {"action": "failed", "error": "LLM không trả trang nào", "source": src.title}

    src_link = src.title                     # slug trơn: wiki chỉ link wiki
    written = _write_pages_evolving(vault, pages, src_link, replace=force)
    gaps = _close_loss_gaps(vault, written[0]["title"], src.title, failed)
    if not failed:   # đoạn trích lỗi → KHÔNG neo: lint còn thấy, lần nạp sau làm lại đủ
        mark_source_ingested(vault, src.path, h)  # frontmatter + ledger → MCP/web/CLI đồng bộ
    # Coverage guard (0-LLM, anti-loss): fact (số/công thức/nội dung) KHÔNG vào được trang → PIN
    # để lần recompile sau bù vào → tự lành, KHÔNG mất thông tin âm thầm. Bổ trợ WiCER (probe 1
    # fact/vòng) bằng QUÉT TOÀN BỘ fact list.
    cov: dict | None = None
    if extracted:
        # Mẫu số = fact KIẾN THỨC: trích dẫn/tài trợ không vào trang là ĐÚNG, không pin chúng.
        know = facts_mod.substantive(extracted) or extracted
        n_cov, missing = facts_mod.coverage(know, "\n".join(b for _, b in pages))
        cov = {"total": len(know), "covered": n_cov, "missing": len(missing)}
        if missing:
            add_fact_pins(vault, pin_key, [str(m.get("fact", "")) for m in missing])
    detail = f"→ {len(written)} trang: " + ", ".join(f"[[{w['title']}]]" for w in written)
    if extracted:
        detail += f" · 2-phase {len(extracted)} facts"
    if cov and cov["missing"]:
        detail += f" · ⚠️ {cov['missing']} fact chưa phủ → đã pin (recompile để bù)"
    if vinfo:
        detail += f" · verify {vinfo['iters']} vòng, pin {len(vinfo['pinned'])} fact"
    detail += _gap_detail(gaps)
    log_event(vault, "ingest", src.title, detail)
    main = written[0]
    out = {
        "action": main["action"], "page": main["page"], "title": main["title"],
        "source": src.title, "pages": written,
        "two_phase": bool(extracted), "n_facts": len(extracted), **gaps,
    }
    if cov:
        out["coverage"] = cov
    if vinfo:
        out["verify"] = vinfo
    return out


def _close_loss_gaps(vault: str | Path, anchor: str, src_title: str, failed: list[int]) -> dict:
    """Sau khi ghi trang (ingest/recompile), 0 LLM: (1) bảng nguồn chưa có số trên trang → chép
    nguyên văn sang trang bảng, (2) đo độ phủ trên SỐ LIỆU CỦA NGUỒN THÔ (không phải trên fact đã
    trích — fact có thể đã rơi 78–93% số liệu mà độ phủ-fact vẫn báo 67–82%), (3) báo đoạn lỗi."""
    from .consolidation import attach_source_tables, source_coverage

    out: dict = {}
    try:
        if tables := attach_source_tables(vault, anchor, src_title):
            out["tables"] = tables
    except Exception as e:  # noqa: BLE001 — bước bù, không được làm hỏng ingest
        out["tables_error"] = str(e)[:200]
    sc = source_coverage(vault, src_title)
    if isinstance(sc.get("numbers"), (list, tuple)) and sc["numbers"][1]:
        out["source_numbers"] = list(sc["numbers"])
    if failed:
        out["failed_chunks"] = failed
    return out


def _gap_detail(gaps: dict) -> str:
    s = ""
    if n := gaps.get("source_numbers"):
        s += f" · số liệu nguồn {n[0]}/{n[1]} ({n[0] / n[1]:.0%})"
    if t := gaps.get("tables"):
        s += f" · {t['tables']} bảng nguyên văn → " + ", ".join(f"[[{p}]]" for p in t["pages"])
    if f := gaps.get("failed_chunks"):
        s += f" · ⚠️ {len(f)} đoạn trích LỖI {f} — chưa neo hash, chạy lại để bù"
    return s


def _pages_text_citing(vault: str | Path, src_title: str) -> str:
    """Thân MỌI trang đang trích nguồn `src_title` (đo độ phủ fact của nguồn trên wiki)."""
    want = cite_slug(src_title)
    return "\n".join(
        p.body for p in iter_wiki_pages(vault)
        if any(cite_slug(str(s)) == want for s in p.meta.get("sources") or [])
    )


def recompile(
    vault: str | Path,
    source: str | Path,
    *,
    verify: bool = True,
    from_cache: bool = True,
    re_extract: bool = False,
    integrate: bool = False,
    skip_above: float = 0.85,
) -> dict:
    """Re-compile wiki từ fact cache (Phase 2 only) — không extract lại trừ khi ``re_extract``.

    Mặc định ``replace=True`` (ghi đè thân trang của nguồn). ``append=True``: VÁ AN TOÀN — trang
    đã có chỉ được NỐI khối mới (không mất phần đã sửa/bổ sung sau lần nạp), trang mới thì tạo;
    nguồn đã phủ ≥ ``skip_above`` fact thì bỏ qua (khỏi tốn LLM). Trả kèm độ phủ fact trước/sau
    (đo trên MỌI trang đang trích nguồn — 2026-12-02: toàn vault mới phủ 49.5% fact đã trích).
    """
    from .. import facts as facts_mod

    src_path = _resolve_in_vault(vault, source)
    if not Path(src_path).exists():
        return {"action": "failed", "error": f"không thấy nguồn: {source}", "source": str(source)}
    src = load_note(src_path)
    fallback = safe_title(src.title.replace("_", " "))
    pin_key = _ledger_key(vault, src.path)

    extracted: list[dict] = []
    if from_cache and not re_extract:
        extracted = facts_mod.load_source_facts(Path(vault), pin_key)
    fresh = not extracted                    # facts sắp trích từ BẢN HIỆN TẠI của nguồn
    failed: list[int] = []
    if not extracted:
        try:
            extracted = facts_mod.extract_facts(
                src.body, source_id=pin_key, source_title=src.title.replace("_", " "),
                failed=failed,
            )
            if extracted:
                facts_mod.save_source_facts(Path(vault), pin_key, extracted)
        except Exception as e:  # noqa: BLE001
            return {"action": "failed", "error": f"extract facts: {e}", "source": src.title}
    if not extracted:
        return {"action": "failed", "error": "không có facts (cache trống)", "source": src.title}

    know = facts_mod.substantive(extracted) or extracted     # mẫu số: fact kiến thức
    cov_before = facts_mod.coverage(know, _pages_text_citing(vault, src.title))[0] / len(know)
    if integrate and cov_before >= skip_above:
        if fresh and not failed:   # fact của bản HIỆN TẠI đã phủ đủ → neo, khỏi báo 'đã đổi' mãi
            mark_source_ingested(vault, src.path)
        return {"action": "skipped", "source": src.title, "n_facts": len(extracted),
                "coverage_before": round(cov_before, 3), "pages": []}
    existing_titles = [p.title for p in iter_wiki_pages(vault)]
    from .. import errorbook

    try:
        constraints = errorbook.select_constraints(vault, f"{src.title}\n{src.body[:2000]}")
    except Exception:  # noqa: BLE001
        constraints = []
    seed = get_fact_pins(vault, pin_key)
    try:
        if verify:
            pages, vinfo = _synthesize_verified(
                src, existing_titles, fallback, constraints=constraints,
                seed_pins=seed, facts=extracted,
            )
            if vinfo.get("pinned"):
                add_fact_pins(vault, pin_key, vinfo["pinned"])
        else:
            pages = _synthesize_from_facts(
                extracted, existing_titles, seed, fallback, constraints,
            )
            vinfo = None
    except Exception as e:  # noqa: BLE001
        return {"action": "failed", "error": str(e), "source": src.title}
    if not pages:
        return {"action": "failed", "error": "LLM không trả trang nào", "source": src.title}

    src_link = src.title                     # slug trơn: wiki chỉ link wiki
    written = _write_pages_evolving(
        vault, pages, src_link, replace=not integrate, integrate=integrate)
    cov_after = facts_mod.coverage(know, _pages_text_citing(vault, src.title))[0] / len(know)
    detail = (f"recompile{' (sửa tại chỗ)' if integrate else ''} → {len(written)} trang · "
              f"{len(extracted)} facts (cache) · phủ {cov_before:.0%} → {cov_after:.0%}")
    if vinfo:
        detail += f" · verify {vinfo['iters']}v pin {len(vinfo['pinned'])}"
    gaps = _close_loss_gaps(vault, written[0]["title"], src.title, failed)
    detail += _gap_detail(gaps)
    log_event(vault, "recompile", src.title, detail)
    if fresh and not failed:
        # Trang vừa dựng từ fact của bản HIỆN TẠI → neo hash mới, nếu không lint báo "NGUỒN ĐÃ ĐỔI"
        # ngay sau khi đã biên dịch lại (2026-12-05: capture upgrade A-MEM/Mem0 → 12 cảnh báo giả).
        # Dùng cache cũ thì KHÔNG neo: fact có thể từ bản trước, drift phải còn hiện.
        mark_source_ingested(vault, src.path)
    main = written[0]
    out: dict = {
        "action": main["action"], "page": main["page"], "title": main["title"],
        "source": src.title, "pages": written, "n_facts": len(extracted),
        "coverage_before": round(cov_before, 3), "coverage_after": round(cov_after, 3), **gaps,
    }
    if vinfo:
        out["verify"] = vinfo
    return out


@batch_index
def recompile_all(
    vault: str | Path,
    *,
    verify: bool = True,
    from_cache: bool = True,
    only_with_cache: bool = True,
    on_progress: Callable[[int, int, str, dict], None] | None = None,
    integrate: bool = False,
    min_facts: int = 0,
) -> dict:
    """Re-compile mọi nguồn có fact cache (hoặc mọi file 00_Inbox).

    ``on_progress``: callback(i, total, rel, res) — in tiến độ (flush) khi batch dài.
    ``append``/``min_facts``: vá an toàn chỉ nguồn có ≥ ``min_facts`` fact (xem `recompile`).
    """
    vault_p = Path(vault)
    inbox = sorted((vault_p / "00_Inbox").glob("*.md"))
    if not inbox:
        return {"total": 0, "ok": 0, "fail": 0, "skipped": 0, "results": []}
    ok, fail, skipped = 0, 0, 0
    results: list[dict] = []
    todo: list[Path] = []
    for path in inbox:
        rel = path.relative_to(vault_p).as_posix()
        pin_key = _ledger_key(vault, path)
        if only_with_cache or min_facts:
            from .. import facts as facts_mod

            n_facts = len(facts_mod.load_source_facts(vault_p, pin_key))
            if (only_with_cache and not n_facts) or n_facts < min_facts:
                skipped += 1
                continue
        todo.append(path)
    total = len(todo)
    for i, path in enumerate(todo, 1):
        rel = path.relative_to(vault_p).as_posix()
        res = recompile(
            vault, rel, verify=verify, from_cache=from_cache, integrate=integrate,
        )
        results.append(res)
        if res.get("action") == "failed":
            fail += 1
        elif res.get("action") == "skipped":
            skipped += 1
        else:
            ok += 1
        if on_progress:
            on_progress(i, total, rel, res)
    log_event(vault, "recompile", "batch", f"{ok} ok, {fail} fail, {skipped} skip / {total}")
    return {
        "total": total, "ok": ok, "fail": fail, "skipped": skipped, "results": results,
    }


@batch_index
def sync_vault(
    vault: str | Path,
    *,
    verify: bool = True,
    ingest_missing: bool = True,
) -> dict:
    """Đồng nhất toàn vault: dọn artifact → recompile cache → ingest nguồn thiếu cache.

    **KHÔNG sửa/xoá** file raw (``00_Inbox``, ``Clippings``) — chỉ ĐỌC raw, ghi ``_Wiki/``.
    """
    vault_p = Path(vault)
    clean = clean_wiki_artifacts(vault_p)

    def _prog(i: int, total: int, rel: str, res: dict) -> None:
        import sys

        mark = "✓" if res.get("action") != "failed" else "✗"
        nf = res.get("n_facts", 0)
        print(f"[{i}/{total}] {mark} {rel} · {nf} facts", flush=True)
        sys.stdout.flush()

    batch = recompile_all(vault_p, verify=verify, on_progress=_prog)
    ingested: list[dict] = []
    if ingest_missing:
        facts_dir = vault_p / "_Wiki" / "_meta" / ".source_facts"
        for path in inbox_files(vault_p):                # 00_Inbox + Clippings (Web Clipper)
            key = _ledger_key(vault_p, path)
            safe = re.sub(r"[^\w.\-]+", "_", key)[:120]
            if (facts_dir / f"{safe}.json").exists():
                continue
            rel = path.relative_to(vault_p).as_posix()
            print(f"[ingest] {rel} (chưa có fact cache)", flush=True)
            ingested.append(
                ingest(vault_p, rel, force=True, verify=verify, two_phase=True)
            )
    rebuild_index(vault_p)
    remaining = pages_with_facts_dump(vault_p)
    log_event(
        vault_p, "sync", "vault",
        f"clean {clean['cleaned']} · recompile {batch['ok']}/{batch['total']} · "
        f"ingest {len(ingested)} mới · facts-dump còn {len(remaining)}",
    )
    return {
        "clean": clean,
        "recompile": batch,
        "ingested": ingested,
        "facts_dump_remaining": len(remaining),
    }


@batch_index
def ingest_folder(
    vault: str | Path, folder: str, *, force: bool = False, verify: bool = True,
    two_phase: bool | None = None,
) -> dict:
    """Batch ingest mọi note raw trong 1 thư mục. Bỏ qua nguồn chưa đổi (tiết kiệm token)."""
    target = (Path(vault) / folder).resolve()
    # Chỉ duyệt THƯ MỤC ĐÍCH (cũ: parse mọi note thô của vault rồi lọc theo thư mục).
    paths = sorted(p for p in target.rglob("*.md")
                   if not any(part in IGNORED_DIRS for part in p.parts))
    results = [
        ingest(vault, p, force=force, verify=verify, two_phase=two_phase)
        for p in paths
    ]
    ok = [r for r in results if r.get("action") not in ("failed", "skipped")]
    skipped = [r for r in results if r.get("action") == "skipped"]
    log_event(vault, "ingest", f"batch {folder}", f"{len(ok)} mới, {len(skipped)} bỏ qua")
    return {"folder": folder, "total": len(paths), "ingested": len(ok),
            "skipped": len(skipped), "results": results}
