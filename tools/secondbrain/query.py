"""Phase 3 — GraphRAG query: local search (entity+neighborhood) + global (community summaries).

Phase 7 — Hybrid Search: Combine BM25 (keyword) + Vector (semantic) + Graph (relational).
Phase 9A — Query Caching: lưu recent queries vào _Meta/query_history.jsonl.

Local search : khớp entity với câu hỏi → lấy 1-hop neighborhood từ Neo4j.
Global search: lấy community summaries có chứa term liên quan.
Hybrid search: Merge BM25 + Vector + Graph results, rank by combined score.
Answer       : LLM tổng hợp từ context local + global, kèm note nguồn.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

logger = logging.getLogger("secondbrain.query")

_CACHE_MAX = 20  # giữ tối đa N entries gần nhất


@dataclass
class AnswerResult:
    answer: str
    source_notes: list[str] = field(default_factory=list)
    local_context: str = ""
    global_context: str = ""


_STOP_WORDS = {
    "tôi", "đã", "gì", "về", "liên", "quan", "đến", "như", "thế",
    "nào", "khi", "mà", "của", "với", "này", "những", "các", "một",
    "trong", "được", "là", "có", "và", "hoặc", "không",
}


def _cache_path() -> Path:
    """Đường dẫn tới query history cache (_Meta/query_history.jsonl)."""
    vault = Path(__file__).parent.parent.parent / "vault" / "_Meta"
    vault.mkdir(parents=True, exist_ok=True)
    return vault / "query_history.jsonl"


def _load_cache() -> list[dict]:
    p = _cache_path()
    if not p.exists():
        return []
    lines = p.read_text(encoding="utf-8").strip().splitlines()
    entries = []
    for line in lines:
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return entries[-_CACHE_MAX:]


def _save_cache(entries: list[dict]) -> None:
    p = _cache_path()
    p.write_text(
        "\n".join(json.dumps(e, ensure_ascii=False) for e in entries[-_CACHE_MAX:]),
        encoding="utf-8",
    )


def _check_cache(question: str, ttl_hours: int = 24) -> AnswerResult | None:
    """Trả về cached answer nếu cùng câu hỏi trong ttl_hours giờ gần nhất."""
    entries = _load_cache()
    now = datetime.now(tz=UTC).isoformat()
    for e in reversed(entries):
        if e.get("question") == question:
            cached_at = e.get("cached_at", "")
            try:
                delta = datetime.fromisoformat(now) - datetime.fromisoformat(cached_at)
                if delta.total_seconds() < ttl_hours * 3600:
                    return AnswerResult(
                        answer=e["answer"] + "\n\n_(cached)_",
                        source_notes=e.get("source_notes", []),
                    )
            except Exception:
                pass
    return None


def _append_cache(question: str, result: AnswerResult) -> None:
    entries = _load_cache()
    entries.append({
        "question": question,
        "answer": result.answer,
        "source_notes": result.source_notes,
        "cached_at": datetime.now(tz=UTC).isoformat(),
    })
    try:
        _save_cache(entries)
    except Exception as e:
        logger.warning(f"Query cache write failed: {e}")


@dataclass
class SearchResult:
    """Phase 14 — Structured search result with provenance."""
    content: str
    source_note: str
    score: float
    pagerank_score: float = 0.0
    seed_distance: int = 0
    provenance_path: list[str] = field(default_factory=list)


def _cosine_sim(a: list[float], b: list[float]) -> float:
    """Cosine similarity giữa 2 vector."""
    if not a or not b:
        return 0.0
    min_len = min(len(a), len(b))
    dot = sum(x * y for x, y in zip(a[:min_len], b[:min_len], strict=False))
    norm_a = sum(x * x for x in a[:min_len]) ** 0.5
    norm_b = sum(x * x for x in b[:min_len]) ** 0.5
    return dot / (norm_a * norm_b + 1e-10)


def _freshness_weight(valid_from: str, halflife_days: int) -> float:
    """Phase 18: trọng số freshness theo exponential half-life.

    Triple mới → ~1.0; cũ hơn half-life → 0.5; rất cũ → tiến về 0.
    valid_from rỗng/invalid → 1.0 (không phạt).
    """
    import math
    from datetime import date

    from .review import _parse_date

    d = _parse_date(valid_from)
    if d is None:
        return 1.0
    age_days = max(0, (date.today() - d).days)
    return math.pow(0.5, age_days / max(1, halflife_days))


def _find_seed_nodes(question: str, session: Any, top_k: int = 10) -> list[dict]:
    """Phase 14: Tìm seed nodes bằng entity name match + BM25 scoring.

    Reuse _search_terms() để extract terms, sau đó query Neo4j.
    Returns list[{id, name, initial_score}].
    """
    terms = _search_terms(question)
    if not terms:
        return []

    _ENTITY_LABELS = ["Concept", "Project", "Person", "Event", "Idea"]
    rows = session.run(
        "MATCH (n)"
        " WHERE any(l IN labels(n) WHERE l IN $labels)"
        "   AND any(term IN $terms WHERE toLower(n.name) CONTAINS toLower(term))"
        " RETURN elementId(n) AS node_id, n.name AS name,"
        "        size([term IN $terms WHERE toLower(n.name) CONTAINS toLower(term)]) AS match_count"
        " LIMIT $top_k",
        labels=_ENTITY_LABELS,
        terms=terms,
        top_k=top_k,
    ).data()

    max_count = max((r["match_count"] for r in rows), default=1)
    return [
        {
            "id": r["node_id"],
            "name": r["name"],
            "initial_score": r["match_count"] / max_count,
        }
        for r in rows
    ]


def _build_query_subgraph(
    seed_nodes: list[dict],
    question: str,
    session: Any,
    max_nodes: int = 50,
    max_hops: int = 2,
) -> Any:
    """Phase 14: Tạo DiGraph với edge weights từ query-content cosine similarity.

    Lazy import networkx — chỉ load khi Phase 14 enabled.
    """
    import networkx as nx  # lazy import

    try:
        from . import embeddings as _emb
        q_emb = _emb.embed(question)
    except Exception:
        q_emb = []

    G = nx.DiGraph()
    seed_ids = {n["id"] for n in seed_nodes}

    for seed in seed_nodes:
        G.add_node(seed["id"], name=seed["name"], score=seed["initial_score"])

    if not seed_ids:
        return G

    seed_names = [n["name"] for n in seed_nodes]
    rows = session.run(
        "MATCH (n)-[r]->(m)"
        " WHERE n.name IN $names"
        "   AND any(l IN labels(m) WHERE l IN ['Concept','Project','Person','Event','Idea'])"
        " RETURN elementId(n) AS src_id, n.name AS src_name,"
        "        elementId(m) AS tgt_id, m.name AS tgt_name,"
        "        type(r) AS rel_type,"
        "        coalesce(r.source_note, '') AS note_ref,"
        "        coalesce(r.valid_from, '') AS valid_from"
        " LIMIT $limit",
        names=seed_names,
        limit=max_nodes * 2,
    ).data()

    from .config import get_settings

    settings = get_settings()
    threshold = settings.edge_weight_threshold

    for row in rows:
        edge_content = f"{row['src_name']} {row['rel_type']} {row['tgt_name']}"
        try:
            if q_emb:
                from . import embeddings as _emb
                edge_emb = _emb.embed(edge_content)
                weight = _cosine_sim(q_emb, edge_emb)
            else:
                weight = 0.5  # fallback nếu embedding unavailable
        except Exception:
            weight = 0.5

        # Phase 18: boost edge mới hơn, phạt edge cũ (freshness)
        if settings.freshness_enabled:
            weight *= _freshness_weight(row.get("valid_from", ""), settings.freshness_halflife_days)

        if weight >= threshold:
            G.add_node(row["tgt_id"], name=row["tgt_name"], note_ref=row["note_ref"])
            G.add_edge(row["src_id"], row["tgt_id"], weight=weight, rel=row["rel_type"])

    # Trim to max_nodes
    if len(G.nodes) > max_nodes:
        top_nodes = sorted(
            G.nodes(data=True),
            key=lambda x: x[1].get("score", 0),
            reverse=True,
        )[:max_nodes]
        keep = {n[0] for n in top_nodes}
        nodes_to_remove = [n for n in list(G.nodes) if n not in keep]
        G.remove_nodes_from(nodes_to_remove)

    return G


def _dynamic_pagerank(
    subgraph: Any,
    seed_nodes: list[dict],
) -> dict[str, float]:
    """Phase 14: PageRank với edge weights + personalization từ seed scores."""
    import networkx as nx  # lazy import

    if len(subgraph.nodes) == 0:
        return {}

    personalization: dict[str, float] = {}
    for seed in seed_nodes:
        if seed["id"] in subgraph.nodes:
            personalization[seed["id"]] = seed["initial_score"]

    if not personalization:
        return {}

    total = sum(personalization.values()) or 1.0
    personalization = {k: v / total for k, v in personalization.items()}

    try:

        scores = nx.pagerank(
            subgraph,
            weight="weight",
            personalization=personalization,
            alpha=0.85,
            max_iter=100,
        )
    except nx.PowerIterationFailedConvergence:
        scores = personalization

    return scores


def _local_search_pagerank(question: str, session: Any) -> tuple[str, list[str]]:
    """Phase 14: PageRank-based local search. Trả về (context_str, source_notes)."""
    from .config import get_settings

    s = get_settings()
    seeds = _find_seed_nodes(question, session, top_k=10)
    if not seeds:
        return "", []

    subgraph = _build_query_subgraph(seeds, question, session, max_nodes=s.subgraph_max_nodes)
    scores = _dynamic_pagerank(subgraph, seeds)

    if not scores:
        return "", []

    top_nodes = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:10]

    lines: list[str] = []
    source_notes: list[str] = []

    for node_id, pr_score in top_nodes:
        node_data = subgraph.nodes.get(node_id, {})
        name = node_data.get("name", str(node_id))
        note_ref = node_data.get("note_ref", "")
        lines.append(f"• {name} (PageRank: {pr_score:.4f})")
        if note_ref:
            source_notes.append(note_ref)

    return "\n".join(lines), source_notes


def classify_query(question: str) -> str:
    """Phase 11A: Phân loại query để route đến chiến lược tìm kiếm phù hợp.

    Returns one of: "local" | "community" | "global" | "multi_hop"

    Heuristic-based (không cần LLM call):
    - local: câu hỏi về entity/khái niệm cụ thể
    - community: câu hỏi về trend/topic summary (tuần, tổng quan)
    - global: câu hỏi architecture/decision level cao
    - multi_hop: câu hỏi nhân quả/chuỗi reasoning
    """
    q = question.lower()
    # Multi-hop: nhân quả, chuỗi lý do
    if any(k in q for k in ("tại sao", "why", "dẫn đến", "gây ra", "bởi vì", "because", "lead to")):
        return "multi_hop"
    # Community/topic summary
    if any(k in q for k in ("tuần", "week", "tổng quan", "overview", "chủ đề", "topic", "trend")):
        return "community"
    # Global architecture
    if any(k in q for k in (
        "kiến trúc", "architecture", "quyết định", "decision", "toàn bộ", "all"
    )):
        return "global"
    # Default: local entity search
    return "local"


def ask(question: str, session: Any, use_cache: bool = True, adaptive: bool = True) -> AnswerResult:
    """Hỏi-đáp GraphRAG: local + global search → LLM answer kèm note nguồn.

    Phase 9A: check query cache trước (TTL 24h). Lưu answer vào cache sau khi generate.
    Phase 11A: adaptive routing — classify query type → dùng chiến lược phù hợp.
    """
    if use_cache:
        cached = _check_cache(question)
        if cached:
            logger.info(f"Cache hit: {question[:60]}")
            return cached

    # Phase 14: check if PageRank is enabled
    from .config import get_settings
    use_pagerank = get_settings().pagerank_enabled

    if adaptive:
        route = classify_query(question)
        logger.info(f"Query route: {route} | PageRank: {use_pagerank} | {question[:60]}")

        if route == "community":
            local_ctx, sources = "", []
            global_ctx = _global_search(question, session)
        elif route == "global":
            local_ctx, sources = _local_search(question, session, use_pagerank=use_pagerank)
            global_ctx = _global_search(question, session)
        elif route == "multi_hop":
            local_ctx, sources = _local_search_deep(question, session)
            global_ctx = _global_search(question, session)
        else:
            # "local" — entity-focused; use PageRank if enabled
            local_ctx, sources = _local_search(question, session, use_pagerank=use_pagerank)
            global_ctx = ""
    else:
        local_ctx, sources = _local_search(question, session, use_pagerank=use_pagerank)
        global_ctx = _global_search(question, session)

    if not local_ctx and not global_ctx:
        return AnswerResult(
            answer=(
                "Không tìm thấy thông tin liên quan trong Knowledge Graph.\n"
                "Hãy chạy `sb graph build --all` và `sb graph communities` trước."
            ),
        )

    # Phase 13: load persona context (cache file, no LLM call)
    persona_ctx = ""
    try:
        from pathlib import Path as _Path

        from .persona import load_persona

        _vault = _Path(__file__).parent.parent.parent / "vault"
        _persona = load_persona(_vault)
        if _persona:
            persona_ctx = _persona.to_system_prompt()
    except Exception:
        pass

    answer_text = _generate_answer(question, local_ctx, global_ctx, persona_ctx=persona_ctx)
    result = AnswerResult(
        answer=answer_text,
        source_notes=sorted(set(sources)),
        local_context=local_ctx,
        global_context=global_ctx,
    )
    if use_cache:
        _append_cache(question, result)
    return result


def _search_terms(question: str) -> list[str]:
    """Tách key terms từ câu hỏi (loại stop words, giữ từ > 3 ký tự)."""
    return [
        w.strip(".,?!:;()[]")
        for w in question.split()
        if len(w) >= 3 and w.lower().strip(".,?!:;") not in _STOP_WORDS
    ][:12]


def _local_search(
    question: str,
    session: Any,
    use_pagerank: bool = False,
) -> tuple[str, list[str]]:
    """Tìm entity + chunk nodes khớp term → lấy 1-hop neighborhood.

    Phase 9C: kết hợp entity-level (ALLOWED_NODE_TYPES) và chunk-level
    để retrieval granularity tốt hơn.
    """
    if use_pagerank:
        return _local_search_pagerank(question, session)

    terms = _search_terms(question)
    if not terms:
        return "", []

    _ENTITY_LABELS = ["Concept", "Project", "Person", "Event", "Idea"]

    entity_rows = session.run(
        "MATCH (n)"
        " WHERE any(l IN labels(n) WHERE l IN $labels)"
        "   AND any(term IN $terms WHERE toLower(n.name) CONTAINS toLower(term))"
        " RETURN n.name AS name, labels(n)[0] AS type,"
        "        coalesce(n.description, '') AS desc"
        " LIMIT 10",
        labels=_ENTITY_LABELS,
        terms=terms,
    ).data()

    # Phase 9C: tìm thêm trong Chunk nodes (sub-note granularity)
    chunk_rows = session.run(
        "MATCH (c:Chunk)"
        " WHERE any(term IN $terms WHERE"
        "   toLower(c.heading) CONTAINS toLower(term)"
        "   OR toLower(c.body) CONTAINS toLower(term))"
        " RETURN c.id AS chunk_id, c.heading AS heading,"
        "        c.body AS body, c.note_title AS note_title"
        " LIMIT 5",
        terms=terms,
    ).data()

    lines: list[str] = []
    source_notes: list[str] = []

    # Chunk hits — hiển thị section cụ thể
    for row in chunk_rows:
        heading = row.get("heading") or "(body)"
        body_preview = (row.get("body") or "")[:200]
        lines.append(f"[Chunk] {row['note_title']} § {heading}:")
        lines.append(f"  {body_preview}")
        if row.get("note_title"):
            source_notes.append(row["note_title"])

    if not entity_rows and not chunk_rows:
        return "", []

    # Entity hits — 1-hop neighborhood
    if entity_rows:
        entity_names = [r["name"] for r in entity_rows]
        neighbors = session.run(
            "MATCH (n)-[r]-(nb)"
            " WHERE n.name IN $names"
            "   AND any(l IN labels(nb) WHERE l IN $labels)"
            " RETURN n.name AS src, type(r) AS rel, nb.name AS tgt,"
            "        coalesce(nb.description, '') AS tgt_desc,"
            "        coalesce(r.source_note, '') AS note_ref"
            " LIMIT 60",
            names=entity_names,
            labels=_ENTITY_LABELS,
        ).data()

        for row in neighbors:
            lines.append(f"• {row['src']} -[{row['rel']}]-> {row['tgt']}")
            if row.get("tgt_desc"):
                lines.append(f"  → {row['tgt_desc']}")
            if row.get("note_ref"):
                source_notes.append(row["note_ref"])

    return "\n".join(lines), source_notes


def _local_search_deep(question: str, session: Any) -> tuple[str, list[str]]:
    """Phase 11A: 2-hop graph traversal cho multi-hop queries (tại sao/nhân quả).

    Khác với _local_search (1-hop), hàm này traverse thêm 1 bước để tìm
    chain reasoning: A→B→C.
    """
    terms = _search_terms(question)
    if not terms:
        return "", []

    _ENTITY_LABELS = ["Concept", "Project", "Person", "Event", "Idea"]

    rows = session.run(
        "MATCH (n)-[r1]-(m)-[r2]-(nb)"
        " WHERE any(l IN labels(n) WHERE l IN $labels)"
        "   AND any(term IN $terms WHERE toLower(n.name) CONTAINS toLower(term))"
        "   AND any(l IN labels(m) WHERE l IN $labels)"
        "   AND any(l IN labels(nb) WHERE l IN $labels)"
        " RETURN n.name AS src, type(r1) AS rel1, m.name AS mid,"
        "        type(r2) AS rel2, nb.name AS tgt,"
        "        coalesce(r1.source_note, r2.source_note, '') AS note_ref"
        " LIMIT 30",
        labels=_ENTITY_LABELS,
        terms=terms,
    ).data()

    lines: list[str] = []
    source_notes: list[str] = []
    for row in rows:
        lines.append(
            f"• {row['src']} -[{row['rel1']}]-> {row['mid']} -[{row['rel2']}]-> {row['tgt']}"
        )
        if row.get("note_ref"):
            source_notes.append(row["note_ref"])

    # Also include 1-hop for completeness
    local_ctx, local_notes = _local_search(question, session)
    if local_ctx:
        lines.append(local_ctx)
        source_notes.extend(local_notes)

    return "\n".join(lines), source_notes


def _global_search(question: str, session: Any) -> str:
    """Lấy community summaries có thành viên khớp với terms trong câu hỏi."""
    rows = session.run(
        "MATCH (c:Community)"
        " WHERE c.summary IS NOT NULL"
        " RETURN c.summary AS s, c.member_names AS m"
        " LIMIT 20"
    ).data()
    if not rows:
        return ""

    terms = [t.lower() for t in _search_terms(question)]
    relevant = [
        r["s"]
        for r in rows
        if any(t in " ".join(m.lower() for m in (r.get("m") or [])) for t in terms)
    ]
    # Nếu không có overlap, trả về 5 summary đầu để LLM tự đánh giá
    return "\n\n---\n\n".join(relevant or [r["s"] for r in rows[:5]])


def hybrid_search(
    question: str,
    session: Any,
    use_vector: bool = True,
    use_graph: bool = True,
    use_bm25: bool = True,
) -> dict[str, Any]:
    """Phase 7: Hybrid search combining BM25 + Vector + Graph.

    Args:
        question: Search query
        session: Neo4j session
        use_vector: Include vector (semantic) search
        use_graph: Include graph (relational) search
        use_bm25: Include BM25 (keyword) search

    Returns:
        dict with keys:
            - bm25_results: list of (term, score) tuples
            - vector_results: list of (entity, similarity_score)
            - graph_results: list of (entity, path, hop_count)
            - merged: final ranked results by combined score
    """
    results = {
        "bm25_results": [],
        "vector_results": [],
        "graph_results": [],
        "merged": [],
    }

    try:
        terms = _search_terms(question)
        if not terms:
            return results

        # BM25: Keyword search (simple term frequency)
        if use_bm25:
            bm25_scores = {}
            for term in terms:
                matches = session.run(
                    "MATCH (n) WHERE toLower(n.name) CONTAINS toLower($term) "
                    "RETURN n.name, size(split(toLower(n.name), toLower($term)))-1 as freq",
                    term=term,
                ).data()
                for match in matches:
                    if isinstance(match["n.name"], str):
                        name = match["n.name"]
                    else:
                        name = match.get("name")
                    if name:
                        freq = match.get("freq", 1)
                        bm25_scores[name] = bm25_scores.get(name, 0) + freq
            results["bm25_results"] = sorted(
                bm25_scores.items(), key=lambda x: x[1], reverse=True
            )[:10]

        # Vector: Semantic search (using vault embedding if available)
        if use_vector:
            try:
                from pathlib import Path

                from . import embeddings, vault_io

                vault_path = Path(__file__).parent.parent.parent / "vault"
                notes = list(vault_io.iter_notes(vault_path))
                if notes:
                    query_emb = embeddings.embed(question)
                    scores = []
                    for note in notes:
                        note_emb = embeddings.embed(note.body[:500])
                        min_len = min(len(query_emb), len(note_emb))
                        q = query_emb[:min_len]
                        n = note_emb[:min_len]
                        dot = sum(a * b for a, b in zip(q, n, strict=False))
                        norm = (sum(a * a for a in q) ** 0.5) + 1e-10
                        score = dot / norm
                        scores.append((note.title, score))
                    results["vector_results"] = sorted(
                        scores, key=lambda x: x[1], reverse=True
                    )[:10]
            except Exception as e:
                logger.warning(f"Vector search unavailable: {e}")

        # Graph: Relational search (1-hop neighborhood)
        if use_graph:
            local_ctx, sources = _local_search(question, session)
            if local_ctx:
                # Extract entities mentioned in graph context
                import re
                entities = re.findall(r"• (.+?) -", local_ctx)
                results["graph_results"] = [(e, 1) for e in entities[:10]]

        # Merge and rank
        all_scores = {}
        for entity, score in results["bm25_results"]:
            all_scores[entity] = all_scores.get(entity, 0) + score
        for entity, score in results["vector_results"]:
            all_scores[entity] = all_scores.get(entity, 0) + score * 0.8
        for entity, _score in results["graph_results"]:
            all_scores[entity] = all_scores.get(entity, 0) + 5  # Graph results heavily weighted

        results["merged"] = sorted(all_scores.items(), key=lambda x: x[1], reverse=True)[:15]

    except Exception as e:
        logger.warning(f"Hybrid search error: {e}")

    return results


def _generate_answer(
    question: str,
    local_ctx: str,
    global_ctx: str,
    persona_ctx: str = "",
) -> str:
    """LLM tổng hợp câu trả lời. Phase 13: inject persona_ctx vào system prompt."""
    from . import llm

    parts: list[str] = []
    if persona_ctx:
        parts.append(f"=== PERSONA CONTEXT ===\n{persona_ctx}")
    if local_ctx:
        parts.append(f"=== QUAN HỆ TRONG GRAPH ===\n{local_ctx}")
    if global_ctx:
        parts.append(f"=== TÓM TẮT CÁC NHÓM CHỦ ĐỀ ===\n{global_ctx}")

    prompt = (
        "Dựa trên thông tin từ Personal Knowledge Graph bên dưới, hãy trả lời câu hỏi.\n\n"
        + "\n\n".join(parts)
        + f"\n\n=== CÂU HỎI ===\n{question}\n\n"
        "Trả lời súc tích, rõ ràng bằng tiếng Việt. "
        "Nếu thông tin không đủ để trả lời chắc chắn, hãy nói rõ."
    )
    return llm.complete(prompt)
