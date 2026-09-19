"""Truy hồi: hybrid BM25 + cosine + PPR + rerank (`search`), `query_context`, `search_raw`."""

from __future__ import annotations

import datetime
import os
import re
from dataclasses import dataclass
from pathlib import Path

from .. import wiki as _w  # tra qua package → monkeypatch còn hiệu lực
from ..vault_io import Note, load_note
from .base import (
    _clip,
    _is_active,
    all_notes_outside_wiki,
    embcache_path,
    index_path,
    iter_wiki_pages,
    log_event,
    wiki_dir,
)
from .ledger import _ledger_key, _resolve_source_cite
from .pages import _alias_map, safe_title, title_resolver
from .privacy import is_sensitive_note
from .text import _bm25_scores, _norm_name, _page_age_days, _recency_score, _tok, coverage_label


@dataclass
class SearchHit:
    title: str
    path: str
    score: float
    snippet: str


def _emb_text(p: Note) -> str:
    return f"{p.title}\n{p.body[:500]}"


def _page_vectors(vault: str | Path, pages: list[Note]) -> list[list[float]]:
    """Vector embedding cho `pages` — cache hash nội dung (chỉ embed trang mới/đổi).

    Cache theo TOÀN BỘ iter_wiki_pages (tập ỔN ĐỊNH) rồi LỌC ra `pages`, KHÔNG cache đúng tập
    con của caller. Vì embed_cached prune cache về đúng tập text mỗi lần có miss, mà các caller
    lọc khác nhau (search gồm moc/guide; evolve/dedupe/dream/weak-tie loại chúng) → nếu mỗi caller
    cache tập con riêng thì prune ĐÈ nhau → re-embed 26/89 trang nav mỗi vòng ingest→search
    (thrash). Cache full set = ổn định (giống lý do linking.py tách file cache riêng).
    """
    from .. import embeddings

    allp = iter_wiki_pages(vault)
    vecs = embeddings.embed_cached([_emb_text(p) for p in allp], embcache_path(vault))
    by_path = {str(p.path): v for p, v in zip(allp, vecs, strict=False)}
    # p.path luôn thuộc iter_wiki_pages (mọi caller lọc từ đó); thiếu → embed lẻ (phòng thủ).
    missing = [p for p in pages if str(p.path) not in by_path]
    if missing:
        for p, v in zip(missing, embeddings.embed([_emb_text(p) for p in missing]), strict=False):
            by_path[str(p.path)] = v
    return [by_path[str(p.path)] for p in pages]


def find_duplicates(vault: str | Path, *, threshold: float = 0.92) -> list[dict]:
    """Cặp trang wiki TRÙNG NGHĨA (cosine ≥ threshold) → đề xuất gộp (0 LLM, DRY-RUN).

    Vì sao cần: bản gần-trùng chiếm chỗ top-k khi search (đo được ~30% slot bị lãng phí ở thí
    nghiệm nhồi 30% bản trùng — docs/personal-ai-verification-plan.md §8-E2), đẩy trang khác ra.
    'keep' = trang nhiều inbound-link hơn (tie: body dài hơn) — bản "canonical" nên giữ;
    'drop' = bản nên gộp vào keep. Ngưỡng 0.92 bắt đúng 26/26 bản nhồi, 0 trang bị oan.
    """
    pages = iter_wiki_pages(vault)
    if len(pages) < 2:
        return []
    try:
        vecs = _w._page_vectors(vault, pages)
    except Exception:  # noqa: BLE001 — offline / thiếu model → không đề xuất gì
        return []
    from .. import embeddings

    inbound: dict[str, int] = {p.title: 0 for p in pages}
    for p in pages:
        for ln in p.wikilinks:
            t = ln.split("|")[0].strip()
            if t in inbound and t != p.title:
                inbound[t] += 1

    out: list[dict] = []
    for i in range(len(pages)):
        for j in range(i + 1, len(pages)):
            # Cặp THIẾT KẾ 2 lớp radar 'X' ↔ 'X (chi tiết)': cùng chủ đề là CHỦ ĐÍCH
            # (tóm tắt ↔ kho đầy đủ) — không phải bản trùng, đừng đề xuất gộp.
            ti = pages[i].title.removesuffix(" (chi tiết)")
            tj = pages[j].title.removesuffix(" (chi tiết)")
            if ti == tj and pages[i].title != pages[j].title:
                continue
            s = embeddings.cosine(vecs[i], vecs[j])
            if s < threshold:
                continue
            a, b = pages[i], pages[j]
            keep, drop = (
                (a, b)
                if (inbound[a.title], len(a.body)) >= (inbound[b.title], len(b.body))
                else (b, a)
            )
            out.append({"score": round(s, 3), "keep": keep.title, "drop": drop.title})
    out.sort(key=lambda x: x["score"], reverse=True)
    return out


def _assoc_graph(pages: list) -> dict[str, set[str]]:
    """Đồ thị [[link]] 2 CHIỀU giữa các trang (liên tưởng không hướng; alias resolve được).

    KHÁC `_link_graph` (dreaming, định nghĩa phía dưới — trả target THÔ kể cả note raw):
    bản này chỉ giữ cạnh wiki↔wiki đã resolve — đặt tên riêng kẻo bị shadow (đã dính thật).
    """
    titles = {p.title for p in pages}
    amap = _alias_map(pages)
    adj: dict[str, set[str]] = {p.title: set() for p in pages}
    for p in pages:
        for m in re.findall(r"\[\[([^\]]+)\]\]", p.body):
            t = m.split("|")[0].strip()
            target = t if t in titles else amap.get(_norm_name(t), "")
            if target and target != p.title and target in adj:
                adj[p.title].add(target)
                adj[target].add(p.title)
    return adj


def _ppr(adj: dict[str, set[str]], seeds: dict[str, float], *,
         alpha: float = 0.15, iters: int = 20) -> dict[str, float]:
    """Personalized PageRank (power iteration) — trí nhớ LIÊN TƯỞNG kiểu HippoRAG-2 trên
    đồ thị [[link]] wiki ĐÃ có sẵn (không cần build graph mới). 0 LLM, O(iters·cạnh)."""
    total = sum(seeds.values()) or 1.0
    pref = {t: v / total for t, v in seeds.items()}
    rank = dict(pref)
    for _ in range(iters):
        nxt = {t: alpha * pref.get(t, 0.0) for t in adj}
        for t, out in adj.items():
            if not out:
                continue
            share = (1 - alpha) * rank.get(t, 0.0) / len(out)
            for u in out:
                if u in nxt:                 # phòng thủ: cạnh trỏ ra ngoài đồ thị → bỏ
                    nxt[u] += share
        rank = nxt
    return rank


def search(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    use_vector: bool = True,
    title_weight: float = 0.20,
    recency_weight: float = 0.10,
    graph_boost: bool = True,
    graph_weight: float = 0.15,
    rerank: bool = False,
) -> list[SearchHit]:
    """Hybrid BM25 + cosine trên trang wiki, + thưởng KHỚP-TIÊU-ĐỀ và prior RECENCY nhẹ.

    Điểm = relevance (0.5·cosine + 0.5·BM25, chuẩn hoá [0,1])
           + `title_weight`·(tỷ lệ từ query có trong tiêu đề)   ← tìm đúng "trang tên nó"
           + `recency_weight`·recency([0,1], decay nửa đời 180d) ← ưu tiên mới, NHẸ.
    `graph_boost`: + `graph_weight`·PPR([[link]]) từ seed top-8 — trí nhớ LIÊN TƯỞNG kiểu
    HippoRAG-2: trang được các hit đầu TRỎ TỚI nổi lên (vd trang Bản đồ link thẳng tới đích).
    Trang có 0 khớp chữ (bm25=cos=0) bị loại → recency/graph KHÔNG kéo trang lạc đề lên.
    Loại trang archived/superseded (temporal hygiene). Fallback BM25-only nếu embedding lỗi."""
    pages = [p for p in iter_wiki_pages(vault) if _is_active(p)]
    if not pages:
        return []

    docs = [_tok(f"{p.title} {p.body}") for p in pages]
    n = len(pages)
    q_terms = _tok(query)
    bm25 = _bm25_scores(docs, q_terms)

    cos = [0.0] * n
    if use_vector:
        try:
            import numpy as np

            from .. import embeddings

            page_vecs = _w._page_vectors(vault, pages)          # cache đĩa, chỉ embed trang mới
            qv = embeddings.embed([query])[0]                 # chỉ embed query mỗi lần hỏi
            pm = np.asarray(page_vecs, dtype=np.float32)     # matmul thay vòng Python thuần
            pm /= np.linalg.norm(pm, axis=1, keepdims=True) + 1e-12
            qa = np.asarray(qv, dtype=np.float32)
            cos = (pm @ (qa / (np.linalg.norm(qa) + 1e-12))).tolist()
        except Exception:  # noqa: BLE001 — offline / no model → BM25-only
            cos = [0.0] * n

    def _norm(xs: list[float]) -> list[float]:
        lo, hi = min(xs), max(xs)
        return [(x - lo) / (hi - lo) if hi > lo else 0.0 for x in xs]

    bn, cn = _norm(bm25), _norm(cos)

    # Precision: khớp TIÊU ĐỀ = tín hiệu "đúng trang" mạnh (tên concept). Tỷ lệ từ query (đã bỏ
    # stopword) xuất hiện trong tiêu đề. title>0 ⟹ bm25>0 → không tự surface trang 0-liên-quan.
    q_set = set(q_terms)
    title_bonus = [
        len(q_set & set(_tok(p.title))) / len(q_set) if q_set else 0.0 for p in pages
    ]
    today = datetime.date.today()
    rec = [_recency_score(_page_age_days(p, today)) for p in pages]

    base = [
        0.5 * cn[i] + 0.5 * bn[i] + title_weight * title_bonus[i] + recency_weight * rec[i]
        for i in range(n)
    ]
    if graph_boost:
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        seeds = {pages[i].title: base[i] for i in order[:8] if bm25[i] > 0 or cos[i] > 0}
        if seeds:
            pr = _ppr(_assoc_graph(pages), seeds)
            prn = _norm([pr.get(p.title, 0.0) for p in pages])
            base = [base[i] + graph_weight * prn[i] for i in range(n)]

    # Reranker cross-encoder OPT-IN (tham số `rerank=True` từ web UI, hoặc env SB_RERANKER=1/=tên
    # model): re-score top-20 hybrid bằng CE rồi xếp lại TRONG cửa sổ đó — trả giá chỉ lúc query
    # (~giây CPU). Guard 0-khớp-chữ giữ nguyên; offline/thiếu model CE → giữ nguyên thứ tự hybrid.
    if rerank or os.environ.get("SB_RERANKER"):
        order = sorted(range(n), key=base.__getitem__, reverse=True)
        top = [i for i in order[:20] if bm25[i] > 0 or cos[i] > 0]
        if top:
            try:
                from .. import embeddings

                ce = embeddings.rerank(
                    query, [f"{pages[i].title}\n{pages[i].body[:1200]}" for i in top]
                )
                cen, hi = _norm(ce), max(base)
                for r, i in enumerate(top):
                    base[i] = hi + 1.0 + cen[r]   # cửa sổ top-20 chiếm đầu, xếp theo CE
            except Exception:  # noqa: BLE001
                pass

    ranked = sorted(range(n), key=base.__getitem__, reverse=True)[:k]
    hits: list[SearchHit] = []
    for i in ranked:
        if bm25[i] == 0 and cos[i] == 0:
            continue                    # 0 khớp chữ → recency/title KHÔNG kéo trang lạc lên
        body = pages[i].body.strip().replace("\n", " ")
        hits.append(
            SearchHit(
                title=pages[i].title,
                path=str(pages[i].path),
                score=round(base[i], 4),
                snippet=body[:200],
            )
        )
    return hits


def _link_graph(pages: list[Note]) -> dict[str, set[str]]:
    """title → tập trang được [[link]] tới (bỏ phần |nhãn)."""
    return {p.title: {t.split("|")[0].strip() for t in p.wikilinks} for p in pages}


def query_context(
    vault: str | Path, question: str, k: int = 8, *, full_body: bool = False,
    graph_hops: int = 1, neighbor_budget: int = 4, exclude_sensitive: bool = True,
    rerank: bool = False,
) -> dict:
    """Truy hồi cho answer/MCP/web: hybrid search xếp hạng → index.md BÙ trang search sót → 1-hop.

    `full_body=True`: kèm TOÀN BỘ thân trang (không cắt) — để LLM tổng hợp đọc FULL PAGE chứ
    không phải snippet 200 ký tự (đúng pattern Karpathy LLM-Wiki).
    `graph_hops=1`: thêm wikilink/backlink 1-hop từ trang direct, có budget riêng.
    """
    all_pages = iter_wiki_pages(vault)
    page_by_title = {
        p.title: p for p in all_pages
        if not exclude_sensitive or not is_sensitive_note(p)
    }
    _canon = title_resolver(page_by_title)
    q_terms = set(_tok(question))
    # 1. Index-first: xếp trang theo SỐ từ NỘI DUNG khớp dòng catalog (khớp nhiều = liên quan hơn)
    # → tránh 1 từ chung kéo trang lạc lên đầu (q_terms đã bỏ stopword Việt/Anh).
    # Tie-break: cùng số khớp thì trang MỚI hơn nhỉnh trước (recency nhẹ, không lấn số-khớp).
    today = datetime.date.today()
    ages = {p.title: _page_age_days(p, today) for p in page_by_title.values()}
    scored: list[tuple[int, float, str]] = []
    ip = index_path(vault)
    if ip.exists():
        for line in ip.read_text(encoding="utf-8").splitlines():
            m = re.match(r"- \[\[([^\]|]+)", line.strip())
            if not m:
                continue
            overlap = len(q_terms & set(_tok(line)))
            if overlap:
                title = m.group(1)
                if title in page_by_title:
                    scored.append((overlap, _recency_score(ages.get(title, 10_000)), title))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    index_matches: list[str] = [t for *_, t in scored]
    # 2. Hybrid search trên nội dung trang = XẾP HẠNG CHÍNH.
    hits = _w.search(vault, question, k=k, rerank=rerank)
    hit_titles = [h.title for h in hits if h.title in page_by_title]
    # Index chỉ BÙ trang search bỏ sót (xếp SAU). Khớp index = đếm âm tiết trùng dòng catalog —
    # tín hiệu yếu (tiếng Việt tách âm tiết 'tổ','chức','định'…): đặt TRƯỚC search từng đẩy trang
    # đúng khỏi top-k (golden 22 câu: recall trang-gold @5 50% vs search 100% — RAGAS 2026-09-18).
    direct = (hit_titles + [t for t in index_matches if t not in hit_titles])[:k]

    # 3. Graph 1-hop: wikilink + backlink từ các trang direct, budget riêng.
    backlink: dict[str, list[str]] = {t: [] for t in page_by_title}
    outgoing: dict[str, list[str]] = {}
    for p in page_by_title.values():
        outs = [c for raw in p.wikilinks if (c := _canon(raw)) and c != p.title]
        outgoing[p.title] = list(dict.fromkeys(outs))
        for c in outgoing[p.title]:
            backlink.setdefault(c, []).append(p.title)
    graph_added: list[str] = []
    linked_from: dict[str, list[str]] = {t: [] for t in direct}
    if graph_hops >= 1 and neighbor_budget > 0:
        for t in direct:
            for cand in outgoing.get(t, []) + backlink.get(t, []):
                if cand in direct or cand in graph_added or cand not in page_by_title:
                    continue
                graph_added.append(cand)
                linked_from[cand] = [t]
                if len(graph_added) >= neighbor_budget:
                    break
            if len(graph_added) >= neighbor_budget:
                break
    ordered = direct + graph_added
    log_event(vault, "query", question[:80])
    snip = {h.title: h.snippet for h in hits}
    pages: list[dict] = []
    for t in ordered:
        note = page_by_title.get(t)
        if note is None:
            continue
        entry = {
            "title": t,
            "snippet": snip.get(t, note.body.strip().replace("\n", " ")[:200]),
            "retrieval_reason": "direct" if t in direct else "graph_1hop",
            "linked_from": linked_from.get(t, []),
            "coverage": coverage_label(note.meta.get("source_count")),
            "status": str(note.meta.get("status", "")),
        }
        if full_body:
            entry["body"] = note.body
        pages.append(entry)
    return {
        "question": question,
        "found": bool(ordered),
        "index_matches": index_matches,
        "pages": pages,
    }


def _enrich_page_bodies(
    vault: str | Path, pages: list[dict], *, direct_limit: int | None = None,
    other_limit: int | None = None,
) -> list[dict]:
    """Nạp lại thân trang đầy đủ (không cắt — ``*_limit=None``)."""
    out: list[dict] = []
    for p in pages:
        title = p.get("title") or ""
        pf = wiki_dir(vault) / f"{safe_title(title)}.md"
        lim = direct_limit if p.get("retrieval_reason") == "direct" else other_limit
        if pf.exists():
            try:
                body = _clip(load_note(pf).body, lim)
                meta = load_note(pf).meta
                p = {
                    **p,
                    "body": body,
                    "sources": list(meta.get("sources") or p.get("sources") or []),
                }
            except (OSError, ValueError):
                pass
        out.append(p)
    return out


def search_raw(
    vault: str | Path,
    query: str,
    k: int = 5,
    *,
    prefer_sources: list[str] | None = None,
    body_limit: int | None = None,
) -> list[dict]:
    """Hybrid Wiki-RAG: tìm note RAW (00_Inbox…) theo keyword (+ ưu tiên sources= trang wiki).

    Trả [{title, path, body, score}] — 0 embedding. ``body_limit=None`` → full body.
    """
    hits: list[dict] = []
    seen: set[str] = set()

    # 1) Ưu tiên raw gắn sources= của trang wiki vừa hit (agent "đào source").
    for cite in prefer_sources or []:
        rp = _resolve_source_cite(vault, str(cite))
        if rp is None:
            continue
        key = str(rp.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            n = load_note(rp)
        except (OSError, ValueError):
            continue
        hits.append({
            "title": n.title,
            "path": _ledger_key(vault, rp),
            "body": _clip(n.body, body_limit),
            "score": 1.0,
        })

    # 2) Keyword overlap trên mọi note ngoài _Wiki.
    q_terms = {t for t in _tok(query) if len(t) > 1}
    if not q_terms and not hits:
        return hits
    scored: list[tuple[float, Note]] = []
    for n in all_notes_outside_wiki(vault):
        key = str(n.path.resolve())
        if key in seen:
            continue
        blob = f"{n.title} {n.body}".lower()
        if not q_terms:
            continue
        overlap = sum(1 for t in q_terms if t in blob)
        if overlap:
            scored.append((overlap / len(q_terms), n))
    scored.sort(key=lambda x: x[0], reverse=True)
    for sc, n in scored:
        if len(hits) >= k:
            break
        key = str(n.path.resolve())
        if key in seen:
            continue
        seen.add(key)
        hits.append({
            "title": n.title,
            "path": _ledger_key(vault, n.path),
            "body": _clip(n.body, body_limit),
            "score": round(sc, 3),
        })
    return hits[:k]
