"""Phase 9B — Auto-generate Obsidian Canvas từ Neo4j community clusters.

Mỗi community trong graph → 1 file `.canvas` trong vault/_Meta/Maps/.
Canvas format: Obsidian JSON với nodes[] (type: file) và edges[].

Usage:
    from .canvas import generate_community_canvas, generate_all_canvases
"""

from __future__ import annotations

import json
import logging
import math
from pathlib import Path
from typing import Any

logger = logging.getLogger("secondbrain.canvas")

# Kích thước node trong Canvas
_NODE_W = 260
_NODE_H = 60
_SPACING_X = 320
_SPACING_Y = 120


def _grid_layout(n: int) -> list[tuple[int, int]]:
    """Sắp xếp n node theo lưới (columns ≈ sqrt(n)), trả về list (x, y)."""
    cols = max(1, math.ceil(math.sqrt(n)))
    positions = []
    for i in range(n):
        row, col = divmod(i, cols)
        positions.append((col * _SPACING_X, row * _SPACING_Y))
    return positions


def _note_path_in_vault(note_name: str, vault_path: Path) -> str | None:
    """Tìm path tương đối của note trong vault (dùng name để match stem)."""
    for p in vault_path.rglob("*.md"):
        if p.stem == note_name:
            return str(p.relative_to(vault_path)).replace("\\", "/")
    return None


def community_to_canvas(
    community_id: int,
    member_names: list[str],
    summary: str,
    relationships: list[dict],
    vault_path: Path,
) -> dict:
    """Tạo Obsidian Canvas JSON từ một community.

    Args:
        community_id: ID của community
        member_names: Tên các node trong community
        summary: LLM summary của community
        relationships: list của {src, rel, tgt} giữa members
        vault_path: Root vault path để resolve note paths

    Returns:
        dict theo Obsidian Canvas JSON spec
    """
    nodes = []
    edges = []
    node_id_map: dict[str, str] = {}  # name → canvas node id

    positions = _grid_layout(len(member_names))
    for i, name in enumerate(member_names):
        node_id = f"node_{community_id}_{i}"
        node_id_map[name] = node_id
        x, y = positions[i]

        note_rel = _note_path_in_vault(name, vault_path)
        if note_rel:
            nodes.append({
                "id": node_id,
                "type": "file",
                "file": note_rel,
                "x": x,
                "y": y,
                "width": _NODE_W,
                "height": _NODE_H,
            })
        else:
            # Entity node không có file → dùng text node
            nodes.append({
                "id": node_id,
                "type": "text",
                "text": name,
                "x": x,
                "y": y,
                "width": _NODE_W,
                "height": _NODE_H,
            })

    # Summary node ở góc trên
    if summary:
        summary_id = f"summary_{community_id}"
        nodes.append({
            "id": summary_id,
            "type": "text",
            "text": f"**Community {community_id}**\n\n{summary[:400]}",
            "x": -_SPACING_X,
            "y": 0,
            "width": _NODE_W + 80,
            "height": max(_NODE_H * 3, len(summary) // 2),
            "color": "1",  # red group color
        })

    # Edges từ relationships
    edge_id = 0
    for rel in relationships:
        src_id = node_id_map.get(rel.get("src", ""))
        tgt_id = node_id_map.get(rel.get("tgt", ""))
        if src_id and tgt_id:
            edges.append({
                "id": f"edge_{community_id}_{edge_id}",
                "fromNode": src_id,
                "toNode": tgt_id,
                "label": rel.get("rel", ""),
                "color": "4" if rel.get("rel") == "CONTRADICTS" else "2",
            })
            edge_id += 1

    return {"nodes": nodes, "edges": edges}


def save_canvas(canvas_data: dict, community_id: int, vault_path: Path) -> Path:
    """Lưu Canvas JSON vào vault/_Meta/Maps/Community_{id}.canvas."""
    maps_dir = vault_path / "_Meta" / "Maps"
    maps_dir.mkdir(parents=True, exist_ok=True)
    out = maps_dir / f"Community_{community_id}.canvas"
    out.write_text(json.dumps(canvas_data, ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info(f"Canvas saved: {out.relative_to(vault_path)}")
    return out


def generate_all_canvases(session: Any, vault_path: Path) -> list[Path]:
    """Query Neo4j → tạo Canvas cho mọi community. Trả về list path đã lưu."""
    communities = session.run(
        "MATCH (c:Community)"
        " WHERE c.summary IS NOT NULL"
        " RETURN c.communityId AS cid, c.member_names AS members, c.summary AS summary"
        " ORDER BY c.communityId"
    ).data()

    if not communities:
        logger.warning("Không có community nào. Chạy `sb graph communities` trước.")
        return []

    results = []
    for row in communities:
        cid = row["cid"]
        members = row["members"] or []
        summary = row["summary"] or ""

        # Lấy relationships giữa members
        rels = session.run(
            "MATCH (a)-[r]->(b)"
            " WHERE a.name IN $names AND b.name IN $names"
            " RETURN a.name AS src, type(r) AS rel, b.name AS tgt"
            " LIMIT 50",
            names=members,
        ).data()

        canvas_data = community_to_canvas(cid, members, summary, rels, vault_path)
        out = save_canvas(canvas_data, cid, vault_path)
        results.append(out)

    return results


def generate_single_canvas(session: Any, community_id: int, vault_path: Path) -> Path | None:
    """Tạo Canvas cho một community cụ thể. Trả về path nếu thành công."""
    row = session.run(
        "MATCH (c:Community {communityId: $cid})"
        " RETURN c.member_names AS members, c.summary AS summary",
        cid=community_id,
    ).single()

    if not row:
        logger.warning(f"Community {community_id} không tồn tại.")
        return None

    members = row["members"] or []
    summary = row["summary"] or ""

    rels = session.run(
        "MATCH (a)-[r]->(b)"
        " WHERE a.name IN $names AND b.name IN $names"
        " RETURN a.name AS src, type(r) AS rel, b.name AS tgt"
        " LIMIT 50",
        names=members,
    ).data()

    canvas_data = community_to_canvas(community_id, members, summary, rels, vault_path)
    return save_canvas(canvas_data, community_id, vault_path)
