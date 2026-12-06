"""Trả lời đa-hop: compositional retrieval (search→read→đi theo [[link]]), frontier bandit."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note
from .answering import (
    _cite_pages,
    _llm_answer,
    _looks_factoid,
    _raw_refs,
    _refine,
    _wants_deeper,
    _wiki_lacks_anchors,
)
from .base import _is_active, index_path, iter_wiki_pages, log_query_stream, wiki_dir
from .ledger import _ledger_key, _resolve_in_vault, _resolve_source_cite
from .pages import safe_title, title_resolver
from .privacy import is_sensitive_note
from .retrieval import search_raw
from .templates import _REPORT_TEMPLATES, _TEMPLATE_QA, detect_mode

# ── Compositional retrieval (composability) — LLM-Wiki SOTA arXiv 2605.25480 ──
# Thay vì 1-shot top-k, agent COMPOSE search→read→đi theo [[link]]→sufficiency→replan.
# Ablation bài gốc: bỏ traversal này −11.7…13.8 F1 (giảm mạnh NHẤT). Multi-hop cần đi cạnh.

_OPEN_ENDED = (
    "liệt kê", "những gì", "có gì", "tổng quan", "danh sách", "gần đây", "so sánh",
    "overview", "list", "what are", "recent", "compare",
)


def _is_open_ended(q: str) -> bool:
    """Câu MỞ/liệt kê → browse-first (đọc index trước); câu có thực thể → search-first."""
    return any(w in q.lower() for w in _OPEN_ENDED)


def wiki_read(vault: str | Path, paths: list[str]) -> list[dict]:
    """Batch-đọc trang (traversal affordance): trả [{title, body, links}] — `links` = wikilink RA
    đã resolve về trang TỒN TẠI, làm đường đi hop tiếp. `path='index'` → đọc directory index.md.

    Reactive CEGAR / LLM-Wiki source dig: path `00_Inbox/...` hoặc slug raw → đọc NGUỒN RAW
    (agent lội ngược khi wiki tóm tắt chưa đủ).
    """
    pages = {p.title: p for p in iter_wiki_pages(vault) if _is_active(p)}
    _canon = title_resolver(pages)
    out: list[dict] = []
    for path in paths:
        if path in ("index", "index.md"):
            ip = index_path(vault)
            if ip.exists():
                out.append({"title": "index", "body": ip.read_text("utf-8")[:2000], "links": []})
            continue
        # RAW source archive: 00_Inbox/x, source:slug, hoặc cite [[slug]]
        raw_path = None
        pl = str(path).strip()
        if pl.startswith("source:"):
            raw_path = _resolve_source_cite(vault, pl[7:].strip())
        elif "00_Inbox" in pl.replace("\\", "/") or pl.endswith(".md"):
            raw_path = _resolve_in_vault(vault, pl)
            if not raw_path.exists():
                raw_path = _resolve_source_cite(vault, pl)
        else:
            # thử như cite raw trước khi wiki
            cand = _resolve_source_cite(vault, pl)
            if cand is not None:
                raw_path = cand
        if raw_path is not None and Path(raw_path).exists():
            try:
                n = load_note(raw_path)
                out.append({
                    "title": n.title,
                    "body": n.body,
                    "links": [],
                    "raw": True,
                    "path": _ledger_key(vault, raw_path),
                })
                continue
            except (OSError, ValueError):
                pass
        canon = _canon(path)
        if not canon or canon not in pages:
            continue
        p = pages[canon]
        links = []
        for lk in p.wikilinks:
            c = _canon(lk)
            if c and c != canon and c not in links:
                links.append(c)
        # Source dig affordance: đưa path raw từ sources= vào links (prefix source:)
        for s in p.meta.get("sources") or []:
            rp = _resolve_source_cite(vault, str(s))
            if rp is not None:
                tag = f"source:{_ledger_key(vault, rp)}"
                if tag not in links:
                    links.append(tag)
        out.append({"title": canon, "body": p.body, "links": links, "raw": False})
    return out


# Bandit budget allocation cho frontier (arXiv 2510.18633): chọn trang tiếp theo cân bằng
# KHAI THÁC (relevance) vs KHÁM PHÁ (UCB) + PHẠT TRÙNG (diversity) → tiêu budget Tmax khôn hơn.
# Reward = relevance − W·max_sim_đã_đọc + C·√(log(steps)/evidence). 0 LLM (cosine sẵn).
# LƯU Ý (kiểm chứng eval): phạt trùng dạng NHÂN (rel·(1−red)) của bài gốc quá mạnh cho wiki —
# trang liên quan (GraphRAG↔Knowledge Graph) cosine cao nhưng CẢ HAI đúng → mất gold (−25pp
# recall). Đổi sang phạt TRỪ NHẸ (W=0.25) → relevance chiếm ưu thế, diversity chỉ nudge.
_UCB_C = 0.1
_DIVERSITY_W = 0.25


def _frontier_vectors(
    vault: str | Path, question: str, pages: list[Note],
) -> tuple[list[float] | None, dict[str, list[float]]]:
    """(query_vec, {title→vec}) để chấm điểm frontier; lỗi/thiếu embedding → (None, {}) ⇒ FIFO."""
    try:
        from .. import embeddings

        qv = embeddings.embed([question])[0]
        vecs = _w._page_vectors(vault, pages)
        return qv, {p.title: v for p, v in zip(pages, vecs, strict=False)}
    except Exception:  # noqa: BLE001 — không có embedding → rơi về FIFO (không sập)
        return None, {}


def _bandit_pick(
    frontier: list[str], qv: list[float], vec_by_title: dict[str, list[float]],
    visited_vecs: list[list[float]], link_count: Counter, steps: int,
    seed_rank: dict[str, int] | None = None, n_seed: int = 0,
) -> int:
    """Chỉ số ứng viên có REWARD cao nhất: relevance − W·trùng + C·UCB(khám phá).
    `rel` = max(cosine, SEED-BOOST) — seed từ search (đã có title-boost/BM25) giữ tín hiệu mạnh,
    tránh bandit cosine-thuần đọc trang gần-nghĩa TRƯỚC trang-đúng-tên (eval: rank tệ hơn)."""
    import math

    from .. import embeddings

    seed_rank = seed_rank or {}
    best_i, best_s = 0, -1e18
    for i, t in enumerate(frontier):
        v = vec_by_title.get(t)
        if v is None:
            s = 0.0
        else:
            rel = embeddings.cosine(qv, v)
            if t in seed_rank and n_seed:        # giữ thứ hạng search (title-boost) cho seed
                rel = max(rel, (n_seed - seed_rank[t]) / n_seed)
            red = max((embeddings.cosine(v, vv) for vv in visited_vecs), default=0.0)
            explore = _UCB_C * math.sqrt(math.log(steps + 2) / (1 + link_count.get(t, 0)))
            s = rel - _DIVERSITY_W * red + explore   # relevance ưu thế, diversity nudge nhẹ
        if s > best_s:
            best_s, best_i = s, i
    return best_i


def _traverse(
    vault: str | Path, question: str, *, max_steps: int = 15, patience: int = 3,
    k: int = 5, use_bandit: bool = True, stop_fn=None, rerank: bool = False,
) -> tuple[list[tuple[str, str]], list[str], int, bool, str]:
    """Đi frontier theo [[link]] (bandit/FIFO) — 0 LLM (trừ `stop_fn`). Dừng: budget `max_steps`
    (Tmax) / `patience` bước không thêm link / `stop_fn(evidence)`→True. Trả
    (evidence[(title,body)], path, steps, stopped, strategy). Tách khỏi tổng-hợp để A/B & test."""
    pages_by_title = {
        p.title: p for p in iter_wiki_pages(vault)
        if _is_active(p) and not is_sensitive_note(p)
    }
    _canon = title_resolver(pages_by_title)
    browse = _is_open_ended(question)
    evidence: list[tuple[str, str]] = []
    path: list[str] = []
    visited: set[str] = set()
    frontier: list[str] = []
    if browse:
        ip = index_path(vault)
        if ip.exists():
            evidence.append(("index", ip.read_text("utf-8")[:1500]))
    seed_rank: dict[str, int] = {}
    # seed frontier (search-first/sau index)
    for h in _w.search(vault, question, k=k, rerank=rerank):
        if h.title not in frontier:
            frontier.append(h.title)
        seed_rank.setdefault(h.title, len(seed_rank))   # giữ thứ hạng search (title-boost)

    qv, vec_by_title = (
        _w._frontier_vectors(vault, question, list(pages_by_title.values()))
        if use_bandit else (None, {})
    )
    n_seed = len(seed_rank)
    visited_vecs: list[list[float]] = []
    link_count: Counter = Counter()
    stall = steps = 0
    stopped = False
    while frontier and steps < max_steps and stall < patience:
        idx = _bandit_pick(
            frontier, qv, vec_by_title, visited_vecs, link_count, steps, seed_rank, n_seed,
        ) if qv is not None else 0
        canon = _canon(frontier.pop(idx))
        if not canon or canon in visited or canon not in pages_by_title:
            continue
        visited.add(canon)
        steps += 1
        p = pages_by_title[canon]
        evidence.append((canon, p.body))
        path.append(canon)
        cv = vec_by_title.get(canon)
        if cv is not None:
            visited_vecs.append(cv)
        added = 0                                  # đi theo [[link]] RA → hop tiếp
        for lk in p.wikilinks:
            c = _canon(lk)
            if not c:
                continue
            link_count[c] += 1                     # bằng chứng (UCB): trang được nhiều trang trỏ
            if c not in visited and c not in frontier:
                frontier.append(c)
                added += 1
        if stop_fn is not None and stop_fn(evidence):
            stopped = True
            break
        stall = 0 if added else stall + 1          # không thêm link mới → tiến gần patience

    strategy = "browse-first" if browse else "search-first"
    return evidence, path, steps, stopped, strategy


def answer_multihop(
    vault: str | Path, question: str, *, max_steps: int = 15, patience: int = 3,
    k: int = 5, suff_threshold: int = 4, mode: str = "auto", history: str = "",
    rerank: bool = False, model: str = "", lang: str = "",
    raw_fallback: bool = True, refine: bool = True,
) -> dict:
    """Compositional retrieval + Reactive CEGAR: traverse wiki → thiếu thì đào RAW → pin.

    Nếu sau traverse ``sufficient=False`` (hoặc chấm lại < threshold): Hybrid Wiki-RAG quét
    raw / source archives, trả lời lại, rồi ``refine_from_counterexample`` (pin+merge).
    """
    history = (history or "").strip()
    seed_q = f"{history[-300:]}\n{question}" if history else question
    force_raw = _wants_deeper(question, history)

    def _enough(evidence: list[tuple[str, str]]) -> bool:
        if force_raw:
            return False  # follow-up đào sâu → không dừng sớm ở wiki
        combined = "\n\n".join(f"## {t}\n{b}" for t, b in evidence)
        try:
            return _w._judge_answerable(combined, question, on_parse_fail=1) >= suff_threshold
        except Exception:  # noqa: BLE001
            return False

    evidence, path, steps, sufficient, strategy = _traverse(
        vault, seed_q, max_steps=max_steps, patience=patience, k=k,
        use_bandit=True, stop_fn=_enough, rerank=rerank,
    )
    page_out = [{"title": t, "retrieval_reason": "direct"} for t, _ in evidence if t != "index"]
    raw_hits: list[dict] = []
    used_fallback = False

    # Evaluate lại; thiếu / force_raw / factoid thiếu neo → đào raw.
    wiki_src = "\n\n".join(f"## {t}\n{b}" for t, b in evidence)
    factoid_dig = (
        raw_fallback and sufficient and not force_raw
        and _looks_factoid(question)
        and _wiki_lacks_anchors(wiki_src, question)
    )
    wiki_score = 5 if sufficient and not force_raw and not factoid_dig else 1
    if raw_fallback and (not sufficient or force_raw or factoid_dig):
        prefer: list[str] = []
        for t, _ in evidence:
            if t == "index":
                continue
            pf = wiki_dir(vault) / f"{safe_title(t)}.md"
            if pf.exists():
                prefer.extend(load_note(pf).meta.get("sources") or [])
        # Cửa sổ kim+fusion trên sources= wiki (bitter lesson) — ngân sách chung, không full paper.
        raw_hits = search_raw(
            vault, seed_q, k=max(5, k), prefer_sources=prefer, body_limit=8_000,
        )
        if raw_hits:
            used_fallback = True
            for h in raw_hits:
                evidence.append((f"RAW:{h['title']}", h["body"]))
            path = list(path) + [f"raw:{h['title']}" for h in raw_hits]

    if not page_out and not raw_hits:
        log_query_stream(vault, question, {"multihop": True, "found": False})
        return {"answer": None, "pages": [], "found": False, "path": path,
                "steps": steps, "strategy": strategy}

    if mode == "auto":
        mode = detect_mode(question)
    template = _REPORT_TEMPLATES.get(mode, _TEMPLATE_QA)
    src = "\n\n".join(f"## {t}\n{b}" for t, b in evidence)
    if used_fallback:
        src = (
            "> ⚠️ Wiki traverse chưa đủ — đã đào RAW (Reactive CEGAR). "
            "Ưu tiên fact RAW; trích [[wiki]] khi dùng claim wiki.\n\n" + src
        )
    try:
        ans = _llm_answer(vault, question, src, template=template, history=history,
                          lang=lang, task="compile", model=model)
    except Exception as e:  # noqa: BLE001
        log_query_stream(vault, question, {"multihop": True, "error": str(e)[:120]})
        return {"answer": None, "pages": _cite_pages(page_out, raw_hits), "found": True,
                "path": path, "steps": steps, "strategy": strategy, "error": str(e),
                "raw_fallback": used_fallback}

    refine_info = _refine(vault, question, raw_hits, [p["title"] for p in page_out],
                          enabled=refine and used_fallback)
    log_query_stream(vault, question, {
        "multihop": True, "strategy": strategy, "steps": steps,
        "sufficient": sufficient, "raw_fallback": used_fallback,
        "raw_n": len(raw_hits), "force_raw": force_raw,
        "refined": bool(refine_info and refine_info.get("pinned")),
    })
    out = {
        "answer": ans, "pages": _cite_pages(page_out, raw_hits), "found": True,
        "path": path, "steps": steps,
        "sufficient": sufficient or used_fallback, "strategy": strategy, "mode": mode,
        "wiki_score": wiki_score, "raw_fallback": used_fallback,
        "raw_pages": _raw_refs(raw_hits),
        "force_raw": force_raw,
    }
    if refine_info is not None:
        out["refine"] = refine_info
    return out
