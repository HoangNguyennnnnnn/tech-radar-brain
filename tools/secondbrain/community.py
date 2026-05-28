"""Phase 3 — Leiden community detection (Neo4j GDS) + LLM community summaries.
Phase 10B — ArchRAG: attributed community detection (kết hợp node attributes).

Pipeline:
1. build_gds_projection()           — structural (Phase 3)
   build_gds_projection_attributed() — với node attributes (Phase 10B, optional)
2. run_leiden()                     — ghi communityId vào mỗi node
3. fetch_communities()              — gom nodes theo communityId
4. generate_summary()               — LLM sinh summary cho mỗi cụm
5. save_community_summaries()       — lưu vào Community nodes
6. drop_gds_projection()            — dọn dẹp sau khi xong
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"
_GDS_GRAPH = "sb-knowledge-graph"

_ENTITY_LABELS = ["Concept", "Project", "Person", "Event", "Idea"]
_GRAPH_RELS = ["RELATES_TO", "DERIVED_FROM", "SUPPORTS", "CONTRADICTS"]


@dataclass
class Community:
    id: int
    member_names: list[str] = field(default_factory=list)
    summary: str = ""


def check_gds(session: Any) -> bool:
    """Kiểm tra Neo4j GDS plugin đã cài chưa."""
    try:
        result = session.run("RETURN gds.version() AS v").single()
        return bool(result and result["v"])
    except Exception:
        return False


def build_gds_projection(session: Any) -> dict[str, int]:
    """Tạo GDS named graph từ entity nodes + semantic relationships (UNDIRECTED).

    Chỉ project các relationship type thực sự tồn tại để tránh lỗi khi graph thưa.
    Leiden yêu cầu UNDIRECTED orientation.
    """
    _drop_projection(session)
    existing_types = {
        row["t"]
        for row in session.run(
            "MATCH (n)-[r]->(m)"
            " WHERE any(l IN labels(n) WHERE l IN $labels)"
            "   AND any(l IN labels(m) WHERE l IN $labels)"
            " RETURN DISTINCT type(r) AS t",
            labels=_ENTITY_LABELS,
        ).data()
    }
    valid_rels = [r for r in _GRAPH_RELS if r in existing_types]
    if not valid_rels:
        # No entity-entity edges yet → return sparse graph so caller can short-circuit
        return {"nodeCount": 0, "relationshipCount": 0}

    rel_map = {r: {"orientation": "UNDIRECTED"} for r in valid_rels}
    result = session.run(
        "CALL gds.graph.project($name, $labels, $rels)"
        " YIELD nodeCount, relationshipCount",
        name=_GDS_GRAPH,
        labels=_ENTITY_LABELS,
        rels=rel_map,
    ).single()
    return {
        "nodeCount": result["nodeCount"] if result else 0,
        "relationshipCount": result["relationshipCount"] if result else 0,
    }


def run_leiden(session: Any) -> int:
    """Chạy Leiden, ghi communityId vào node. Trả về số community phát hiện."""
    result = session.run(
        "CALL gds.leiden.write($name, {"
        "  writeProperty: 'communityId',"
        "  maxLevels: 10,"
        "  randomSeed: 42"
        "})"
        " YIELD communityCount",
        name=_GDS_GRAPH,
    ).single()
    return int(result["communityCount"]) if result else 0


def fetch_communities(session: Any) -> list[Community]:
    """Lấy các community từ entity nodes đã có communityId (chỉ cụm > 1 node)."""
    rows = session.run(
        "MATCH (n)"
        " WHERE n.communityId IS NOT NULL"
        "   AND any(l IN labels(n) WHERE l IN $labels)"
        " WITH n.communityId AS cid, collect(n.name) AS members"
        " WHERE size(members) > 1"
        " RETURN cid, members"
        " ORDER BY size(members) DESC",
        labels=_ENTITY_LABELS,
    ).data()
    return [Community(id=int(r["cid"]), member_names=r["members"]) for r in rows]


def generate_summary(community: Community) -> str:
    """LLM sinh summary cho một community dựa trên tên các thành viên."""
    from . import llm

    template = (_PROMPTS_DIR / "community_summary.txt").read_text(encoding="utf-8")
    members_text = "\n".join(f"- {n}" for n in community.member_names)
    return llm.complete(template.format(members=members_text)).strip()


def save_community_summaries(session: Any, communities: list[Community]) -> None:
    """Upsert Community nodes với summary vào Neo4j."""
    for c in communities:
        session.run(
            "MERGE (com:Community {communityId: $cid})"
            " SET com.name = $name,"
            "     com.summary = $summary,"
            "     com.member_names = $members",
            cid=c.id,
            name=f"Community_{c.id}",
            summary=c.summary,
            members=c.member_names,
        )


def build_gds_projection_attributed(
    session: Any,
    node_attrs: list[str] | None = None,
) -> dict[str, int]:
    """Phase 10B — ArchRAG: tạo GDS projection với node attributes.

    Node attributes (domain_tag, confidence, importance) được đưa vào projection
    để Leiden có thể tính attribute similarity khi phân cụm.

    Args:
        node_attrs: Danh sách property names của node cần include.
                    Mặc định: ["communityId"] (chỉ cần để Leiden ghi lại).

    Returns:
        dict nodeCount/relationshipCount
    """
    _drop_projection(session)
    attrs = node_attrs or ["communityId"]

    existing_types = {
        row["t"]
        for row in session.run(
            "MATCH (n)-[r]->(m)"
            " WHERE any(l IN labels(n) WHERE l IN $labels)"
            "   AND any(l IN labels(m) WHERE l IN $labels)"
            " RETURN DISTINCT type(r) AS t",
            labels=_ENTITY_LABELS,
        ).data()
    }
    valid_rels = [r for r in _GRAPH_RELS if r in existing_types]
    if not valid_rels:
        return {"nodeCount": 0, "relationshipCount": 0}

    rel_map = {r: {"orientation": "UNDIRECTED"} for r in valid_rels}

    # Kiểm tra properties thực sự tồn tại trên nodes trước khi project
    existing_props = set()
    for prop in attrs:
        count = session.run(
            "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $labels)"
            f"   AND n.{prop} IS NOT NULL RETURN count(n) AS c",
            labels=_ENTITY_LABELS,
        ).single()
        if count and count["c"] > 0:
            existing_props.add(prop)

    node_spec: dict = {label: {"properties": list(existing_props)} for label in _ENTITY_LABELS}

    result = session.run(
        "CALL gds.graph.project($name, $nodes, $rels)"
        " YIELD nodeCount, relationshipCount",
        name=_GDS_GRAPH,
        nodes=node_spec,
        rels=rel_map,
    ).single()
    return {
        "nodeCount": result["nodeCount"] if result else 0,
        "relationshipCount": result["relationshipCount"] if result else 0,
    }


def drop_gds_projection(session: Any) -> None:
    _drop_projection(session)


def _drop_projection(session: Any) -> None:
    try:
        session.run(f"CALL gds.graph.drop('{_GDS_GRAPH}', false)")
    except Exception:
        pass
