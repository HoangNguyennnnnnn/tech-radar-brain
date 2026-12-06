"""Trả lời 1-hop: truy hồi → LLM theo mẫu báo cáo, fallback RAW khi wiki nông (Reactive CEGAR)."""

from __future__ import annotations

import datetime
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note
from .base import add_fact_pins, iter_wiki_pages, log_event, log_query_stream, recent_log, wiki_dir
from .consolidation import _extract_quantitative_blocks
from .ingestion import _diagnose_lost
from .memory import merge_page
from .pages import safe_title
from .retrieval import _enrich_page_bodies, _query_needles, query_context, search_raw
from .templates import _REPORT_TEMPLATES, _TEMPLATE_QA, _apply_lang, detect_mode
from .text import _norm_name, _page_age_days, _tok


def _recent_activity_block(vault: str | Path, *, log_n: int = 15, pages_n: int = 8) -> str:
    """Khối 'hoạt động gần đây' cho daily/news: log.md mới nhất + trang mới cập nhật nhất."""
    lines: list[str] = []
    heads = recent_log(vault, n=log_n)
    if heads:
        lines.append("## Nhật ký gần đây (log.md)")
        lines.extend(heads)
    today = datetime.date.today()
    fresh = sorted(iter_wiki_pages(vault), key=lambda p: _page_age_days(p, today))[:pages_n]
    if fresh:
        lines.append("\n## Trang mới cập nhật nhất")
        lines += [f"- [[{p.title}]] (updated {p.meta.get('updated', '?')})" for p in fresh]
    return "\n".join(lines)


# Câu follow-up muốn ĐÀO SÂU → luôn thử RAW dù judge wiki đã ≥ threshold.
_WIDE_BUDGET = 36_000   # nới ngân sách wiki khi trọng tài nói thiếu (3× mặc định) — xem answer()
_RAW_LIMIT = 8_000      # ngân sách CHUNG cửa sổ RAW (bitter lesson) — không nhét nguyên paper 50 KB
_DEEPER_MARKERS = (
    "cụ thể", "chi tiết hơn", "giải thích sâu", "đào sâu", "nói rõ hơn", "thêm số liệu",
    "more detail", "elaborate", "explain more", "go deeper", "deep dive", "be specific",
)


_FACTOID_MARKERS = (
    "bao nhiêu", "tỷ lệ", "giá", "usd", "chi phí", "how many", "how much",
    "what is the", "which", "là bao nhiêu", "mức giá", "số liệu",
)


def _looks_factoid(question: str) -> bool:
    """Câu hỏi kim (số/giá/ID) — wiki tóm tắt hay thiếu → đào RAW dù judge điểm cao."""
    q = (question or "").strip().lower()
    if not q:
        return False
    if _query_needles(question):
        return True
    return any(m in q for m in _FACTOID_MARKERS)


def _wiki_lacks_anchors(wiki_src: str, question: str) -> bool:
    """True khi wiki context không chứa kim / neo từ câu hỏi → đào RAW dù score ≥ threshold."""
    low = (wiki_src or "").lower()
    if not low.strip():
        return True
    needles = _query_needles(question)
    if needles:
        return not any(n.lower() in low for n in needles)
    terms = [t for t in _tok(question) if len(t) > 4][:8]
    if not terms:
        return False
    return sum(1 for t in terms if t in low) < max(1, (len(terms) + 2) // 3)


def _wants_deeper(question: str, history: str = "") -> bool:
    """True khi user đòi sâu hơn / câu tiếp nối quá ngắn (phụ thuộc history)."""
    q = (question or "").strip().lower()
    if any(m in q for m in _DEEPER_MARKERS):
        return True
    # Follow-up ngắn ("cụ thể hơn đi", "rồi sao?") — retrieval theo đúng câu này sẽ nhiễu.
    if history.strip() and len(q) <= 48 and len(q.split()) <= 8:
        return True
    return False


def _cite_pages(
    pages: list[dict], raw_hits: list[dict] | None = None, *, max_direct: int = 5,
) -> list[dict]:
    """NGUỒN UI: chỉ direct hit (+ RAW) — bỏ graph_1hop nhiễu (Cosine/BM25 lạc đề)."""
    direct = [p for p in pages if p.get("retrieval_reason", "direct") == "direct"]
    if not direct:
        direct = list(pages)
    cite = [
        {"title": p["title"], "snippet": p.get("snippet", ""), "retrieval_reason": "direct"}
        for p in direct[:max_direct]
    ]
    for h in raw_hits or []:
        t = h.get("title") or ""
        if not t:
            continue
        label = t if t.startswith("RAW:") else f"RAW: {t}"
        if any(c["title"] == label or c["title"] == t for c in cite):
            continue
        cite.append({
            "title": label,
            "snippet": (h.get("body") or "")[:160].replace("\n", " "),
            "retrieval_reason": "raw",
            "path": h.get("path"),
        })
    return cite


def refine_from_counterexample(
    vault: str | Path,
    question: str,
    raw_hits: list[dict],
    wiki_titles: list[str],
) -> dict:
    """Query-driven pin + merge: fact từ RAW (counterexample) → pin bền → bổ sung wiki.

    WiCER Real Query Stream: câu hỏi khó = probe; fact cứu được ghim để lần sau wiki đủ.
    """
    if not raw_hits:
        return {"pinned": [], "updated": [], "action": "noop"}
    # Bundle raw → diagnose facts missing for this question.
    raw_body = "\n\n".join(f"# {h['title']}\n{h['body']}" for h in raw_hits)
    src = Note(path=Path("raw-bundle.md"), meta={}, body=raw_body)
    wiki_body = ""
    for t in wiki_titles:
        pf = wiki_dir(vault) / f"{safe_title(t)}.md"
        if pf.exists():
            wiki_body += f"\n\n## {t}\n{load_note(pf).body}"
    try:
        facts = _diagnose_lost(src, wiki_body or "(wiki trống)", question)
    except Exception:  # noqa: BLE001
        facts = []
    targets = [
        safe_title(t) for t in wiki_titles
        if (wiki_dir(vault) / f"{safe_title(t)}.md").exists()
    ]
    if not targets and wiki_titles:
        targets = [safe_title(wiki_titles[0])]
    # Nếu không có trang wiki → không merge (chỉ pin theo câu hỏi).
    pin_key = targets[0] if targets else f"query:{_norm_name(question)[:40]}"
    if facts:
        add_fact_pins(vault, pin_key, facts)

    updated: list[str] = []
    if targets and (facts or raw_hits):
        # Merge fact (+ đoạn quant novel) vào trang chính liên quan.
        bullets = "\n".join(f"- {f}" for f in facts) if facts else ""
        quant = _extract_quantitative_blocks(raw_hits[0]["body"], limit=4000)
        if quant:      # khối đã nằm ở trang KHÁC → đừng dán lại (gốc của 16 cặp trang trùng cũ)
            from .memory import drop_owned_elsewhere

            quant = drop_owned_elsewhere(vault, targets[0], quant).strip()
        addition = "## Cập nhật từ truy vấn (Reactive CEGAR)\n\n"
        addition += f"> Câu hỏi: {question[:200]}\n\n"
        if bullets:
            addition += f"**Fact đã pin:**\n{bullets}\n\n"
        if quant:
            addition += quant
        if facts or quant:
            try:
                merge_page(
                    vault, targets[0], addition,
                    sources=[f"[[{h['title']}]]" for h in raw_hits[:3]],
                )
                updated.append(targets[0])
            except Exception:  # noqa: BLE001
                pass
    log_event(
        vault, "refine", pin_key,
        f"query-driven: pin {len(facts)} fact → {', '.join(updated) or '—'}",
    )
    return {
        "action": "refined" if updated or facts else "noop",
        "pinned": facts,
        "pin_key": pin_key,
        "updated": updated,
        "raw_n": len(raw_hits),
    }


def _llm_answer(
    vault: str | Path, question: str, src: str, *, template: str, history: str,
    lang: str, task: str, model: str,
) -> str:
    """Hồ sơ chủ nhân + hội thoại trước + MẪU báo cáo → LLM. Lỗi LLM ném cho caller xử lý."""
    from .. import llm

    persona = _w.load_persona(vault)
    prompt = (
        (f"# Hồ sơ chủ nhân\n{persona}\n\n" if persona else "")
        + (f"# Hội thoại trước (bối cảnh, tham chiếu khi câu hỏi tiếp nối)\n{history}\n\n"
           if history else "")
        + template.format(question=question, src=src)
    )
    prompt, sys = _apply_lang(prompt, lang)
    return llm.complete(prompt, task=task, model=(model or None), system=sys).strip()


def _refine(
    vault: str | Path, question: str, raw_hits: list[dict], wiki_titles: list[str], *,
    enabled: bool,
) -> dict | None:
    """Đã phải đào RAW → pin fact vào wiki (Reactive CEGAR). Lỗi refine không hỏng câu trả lời."""
    if not (enabled and raw_hits):
        return None
    try:
        return refine_from_counterexample(vault, question, raw_hits, wiki_titles=wiki_titles)
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:200]}


def _raw_refs(raw_hits: list[dict]) -> list[dict]:
    return [{"title": h["title"], "path": h["path"]} for h in raw_hits]


def answer(
    vault: str | Path, question: str, k: int = 8, *, mode: str = "auto",
    task: str = "compile", history: str = "", rerank: bool = False,
    model: str = "", lang: str = "",
    raw_fallback: bool = True, refine: bool = True, suff_threshold: int = 4,
) -> dict:
    """Khép vòng query: truy hồi wiki → (thiếu thì) Hybrid Wiki-RAG raw → pin/recompile.

    Reactive CEGAR / query-driven refinement (WiCER + LLM-Wiki):
    1) Trả lời từ wiki nhẹ.
    2) Chấm đủ chưa (`_judge_answerable`); nếu < ``suff_threshold`` và ``raw_fallback``:
       quét 00_Inbox (+ sources của trang hit) → trả lời lại bằng wiki+raw.
    3) ``refine=True``: fact từ raw → pin bền + merge vào trang wiki liên quan (lần sau khỏi quét).
    """
    if mode == "auto":
        mode = detect_mode(question)
    template = _REPORT_TEMPLATES.get(mode, _TEMPLATE_QA)

    history = (history or "").strip()
    retrieval_q = f"{history[-300:]}\n{question}" if history else question
    res = query_context(vault, retrieval_q, k=k, full_body=True, rerank=rerank)
    pages = _enrich_page_bodies(vault, res["pages"])
    activity = _recent_activity_block(vault) if mode in ("daily", "news") else ""
    # Wiki trống → vẫn thử raw (nếu bật fallback) trước khi báo không thấy.
    if not pages and not activity and not (
        raw_fallback and search_raw(vault, retrieval_q, k=max(k, 5))
    ):
        log_query_stream(vault, question, {"mode": mode, "found": False})
        return {"answer": None, "pages": [], "found": False, "mode": mode}

    def _hdr(p: dict) -> str:
        cov = p.get("coverage")
        flag = " ⚠️CHƯA KIỂM CHỨNG" if p.get("status") in ("unverified", "draft") else ""
        tag = f" (coverage: {cov}{flag})" if cov else ""
        reason = p.get("retrieval_reason") or "direct"
        return f"## {p['title']} [{reason}]{tag}\n{p.get('body') or p['snippet']}"

    wiki_src = "\n\n".join(_hdr(p) for p in pages)
    if activity:
        wiki_src = f"{activity}\n\n{wiki_src}" if wiki_src else activity

    # Chấm wiki đủ chưa (Reactive CEGAR evaluate). Follow-up "cụ thể hơn" → luôn đào RAW.
    force_raw = _wants_deeper(question, history)
    wiki_score = 5
    if raw_fallback and wiki_src.strip() and not force_raw:
        try:
            wiki_score = _w._judge_answerable(wiki_src, question, on_parse_fail=3)
        except Exception:  # noqa: BLE001
            wiki_score = 3
    elif force_raw:
        wiki_score = 2  # ép nhánh raw; vẫn giữ wiki trong context

    raw_hits: list[dict] = []
    used_fallback = False
    # Wiki bị CẮT theo ngân sách mà trọng tài nói "chưa đủ" → NỚI NGÂN SÁCH WIKI trước (rẻ, local,
    # đúng tầng) rồi chấm lại 1 lần; chỉ khi vẫn thiếu mới lội RAW. Nếu không, mỗi lần cắt bớt lại
    # đẩy sang nhánh raw (note arXiv toàn văn 50 KB) → tiết kiệm chỗ này, tiêu gấp mấy chỗ kia.
    if (raw_fallback and not force_raw and wiki_score < suff_threshold
            and any(p.get("body_trimmed") or p.get("body_omitted") for p in pages)):
        wide = query_context(vault, retrieval_q, k=k, full_body=True, rerank=rerank,
                             body_budget=_WIDE_BUDGET)["pages"]
        wide_src = "\n\n".join(_hdr(p) for p in wide)
        if len(wide_src) > len(wiki_src):
            try:
                wide_score = _w._judge_answerable(wide_src, question, on_parse_fail=3)
            except Exception:  # noqa: BLE001
                wide_score = wiki_score
            if wide_score > wiki_score:
                pages, wiki_src, wiki_score = wide, wide_src, wide_score
                if activity:
                    wiki_src = f"{activity}\n\n{wiki_src}"
    # Factoid + wiki thiếu neo (số/ID/tên hiếm) → đào RAW dù judge wiki ≥ threshold.
    # Đo bitter_llm: abstain ~50% vì wiki nông mà judge vẫn "đủ" với đoạn khái niệm.
    factoid_dig = (
        raw_fallback and not force_raw and pages
        and wiki_score >= suff_threshold
        and _looks_factoid(question)
        and _wiki_lacks_anchors(wiki_src, question)
    )
    if factoid_dig:
        wiki_score = min(wiki_score, suff_threshold - 1)

    if raw_fallback and (wiki_score < suff_threshold or not pages or force_raw):
        prefer: list[str] = []
        # force_raw = "đào sâu CÙNG chủ đề" → sources của trang đang bàn là manh mối DUY NHẤT
        # khi follow-up ngắn ("cụ thể hơn đi") không có từ khoá trùng raw. Cùng luật với
        # answer_multihop (vốn luôn gom prefer). Factoid dig cũng cần prefer.
        if wiki_score >= 3 or force_raw or factoid_dig:
            for p in pages:
                prefer.extend(p.get("sources") or [])
                pf = wiki_dir(vault) / f"{safe_title(p['title'])}.md"
                if pf.exists():
                    prefer.extend(load_note(pf).meta.get("sources") or [])
        raw_hits = search_raw(
            vault, question, k=max(5, k // 2), prefer_sources=prefer,
            body_limit=_RAW_LIMIT,     # ngân sách cửa sổ RAW (semantic/keyword), không full paper
        )
        if raw_hits:
            used_fallback = True

    src = wiki_src
    if raw_hits:
        raw_block = "\n\n".join(
            f"## RAW: {h['title']}\n{h['body']}" for h in raw_hits
        )
        src = (
            f"{wiki_src}\n\n# Nguồn RAW (fallback — wiki thiếu chi tiết)\n{raw_block}"
            if wiki_src.strip() else
            f"# Nguồn RAW\n{raw_block}"
        )
        if used_fallback:
            # Nhắc LLM: ưu tiên fact raw khi wiki nông; vẫn trích [[wiki]] khi có.
            src = (
                "> ⚠️ Wiki chưa đủ chi tiết cho câu hỏi — đã bổ sung RAW. "
                "Ưu tiên số liệu/công thức từ RAW; trích [[trang wiki]] khi dùng claim wiki.\n\n"
                + src
            )

    try:
        ans = _llm_answer(vault, question, src, template=template, history=history,
                          lang=lang, task=task, model=model)
    except Exception as e:  # noqa: BLE001 — không có LLM → fallback trả pages
        log_query_stream(vault, question, {"mode": mode, "error": str(e)[:120]})
        return {"answer": None, "pages": _cite_pages(pages, raw_hits), "found": True,
                "error": str(e), "mode": mode, "wiki_score": wiki_score,
                "raw_fallback": used_fallback, "raw_pages": _raw_refs(raw_hits)}

    refine_info = _refine(
        vault, question, raw_hits, enabled=refine and used_fallback,
        wiki_titles=[p["title"] for p in pages if p.get("retrieval_reason", "direct") == "direct"],
    )
    log_query_stream(vault, question, {
        "mode": mode, "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_n": len(raw_hits), "pages": [p["title"] for p in pages][:8],
        "force_raw": force_raw,
        "refined": bool(refine_info and refine_info.get("pinned")),
    })
    out = {
        "answer": ans, "pages": _cite_pages(pages, raw_hits), "found": True, "mode": mode,
        "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_pages": _raw_refs(raw_hits), "force_raw": force_raw,
    }
    if refine_info is not None:
        out["refine"] = refine_info
    return out
