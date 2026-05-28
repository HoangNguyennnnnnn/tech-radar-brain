"""Phase 3 — Upsert Note nodes và triples vào Neo4j (idempotent via MERGE).

Lưu ý bảo mật: các label/relation type trong f-string Cypher đều được validate
trước bằng ALLOWED_NODE_TYPES / ALLOWED_REL_TYPES — không bao giờ đến từ input người dùng thô.
"""

from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager
from typing import Any

from .config import get_settings
from .extract import ALLOWED_NODE_TYPES, ALLOWED_REL_TYPES, ENTITY_NODE_TYPES, Hyperedge, Triple
from .vault_io import Chunk, Note


@contextmanager
def get_session() -> Generator[Any, None, None]:
    from neo4j import GraphDatabase

    s = get_settings()
    driver = GraphDatabase.driver(s.neo4j_uri, auth=(s.neo4j_user, s.neo4j_password))
    try:
        with driver.session() as session:
            yield session
    finally:
        driver.close()


def ensure_constraints(session: Any) -> None:
    """Tạo uniqueness constraints lần đầu setup (idempotent)."""
    for label in (*ALLOWED_NODE_TYPES, "Note"):
        session.run(
            f"CREATE CONSTRAINT IF NOT EXISTS FOR (n:{label}) REQUIRE n.name IS UNIQUE"
        )
    session.run(
        "CREATE CONSTRAINT IF NOT EXISTS FOR (c:Community) REQUIRE c.communityId IS UNIQUE"
    )
    # Phase 9A: Chunk nodes
    session.run(
        "CREATE CONSTRAINT IF NOT EXISTS FOR (c:Chunk) REQUIRE c.id IS UNIQUE"
    )


def upsert_note(session: Any, note: Note) -> None:
    session.run(
        "MERGE (n:Note {name: $title})"
        " SET n.path = $path, n.tags = $tags, n.created = $created,"
        "     n.importance = $importance",
        title=note.title,
        path=str(note.path),
        tags=note.tags,
        created=str(note.meta.get("created", "")),
        importance=note.importance,
    )


def upsert_chunk(session: Any, chunk: Chunk) -> None:
    """Upsert Chunk node và edge Note→Chunk (Phase 9A — NodeRAG chunk granularity).

    Idempotent: MERGE theo chunk.id.
    """
    session.run(
        "MERGE (c:Chunk {id: $id})"
        " SET c.heading = $heading, c.body = $body,"
        "     c.note_title = $note_title, c.note_path = $note_path",
        id=chunk.id,
        heading=chunk.heading,
        body=chunk.body[:2000],  # cap để tránh quá lớn trong graph
        note_title=chunk.note_title,
        note_path=chunk.note_path,
    )
    session.run(
        "MATCH (n:Note {name: $note_title})"
        " MATCH (c:Chunk {id: $chunk_id})"
        " MERGE (n)-[:HAS_CHUNK]->(c)",
        note_title=chunk.note_title,
        chunk_id=chunk.id,
    )


def upsert_triple(session: Any, triple: Triple, note_title: str) -> None:
    """Upsert subject, object, relationship và MENTIONS edge (4 MERGE statements).

    Dùng f-string cho label vì Neo4j driver không hỗ trợ parameterized labels.
    An toàn: triple.is_valid đảm bảo type chỉ từ ALLOWED_NODE_TYPES/REL_TYPES.
    """
    if not triple.is_valid:
        return

    # Upsert subject
    session.run(
        f"MERGE (n:{triple.subject_type} {{name: $name}})"
        " ON CREATE SET n.description = $desc"
        " ON MATCH SET n.description = coalesce($desc, n.description)",
        name=triple.subject,
        desc=triple.description or None,
    )
    # Upsert object
    session.run(
        f"MERGE (n:{triple.object_type} {{name: $name}})",
        name=triple.object_,
    )
    # Upsert relationship
    session.run(
        f"MATCH (a:{triple.subject_type} {{name: $subj}})"
        f" MATCH (b:{triple.object_type} {{name: $obj}})"
        f" MERGE (a)-[r:{triple.relation}]->(b)"
        " SET r.source_note = $note",
        subj=triple.subject,
        obj=triple.object_,
        note=note_title,
    )
    # Note → entity MENTIONS
    session.run(
        f"MATCH (note:Note {{name: $nt}})"
        f" MATCH (entity:{triple.subject_type} {{name: $en}})"
        " MERGE (note)-[:MENTIONS]->(entity)",
        nt=note_title,
        en=triple.subject,
    )


def upsert_relation_node(
    session: Any,
    relation_name: str,
    subject: str,
    subject_type: str,
    obj: str,
    object_type: str,
    context: str = "",
) -> None:
    """Upsert Relation-as-node + CONTEXT_OF edges (Phase 9C — NodeRAG heterogeneous).

    Thay vì chỉ có edge (A)-[REL]->(B), tạo node (:Relation) làm trung gian:
    (A) <-[:CONTEXT_OF]- (:Relation {name, context}) -[:CONTEXT_OF]-> (B)

    Idempotent: MERGE theo relation_name.
    """
    if subject_type not in ENTITY_NODE_TYPES or object_type not in ENTITY_NODE_TYPES:
        return

    rel_node_name = f"{subject}::{relation_name}::{obj}"
    session.run(
        "MERGE (r:Relation {name: $name})"
        " SET r.context = $context, r.subject = $subj, r.object = $obj",
        name=rel_node_name,
        context=context,
        subj=subject,
        obj=obj,
    )
    # CONTEXT_OF edges về subject và object
    session.run(
        f"MATCH (r:Relation {{name: $rel_name}})"
        f" MATCH (a:{subject_type} {{name: $subj}})"
        " MERGE (r)-[:CONTEXT_OF]->(a)",
        rel_name=rel_node_name,
        subj=subject,
    )
    session.run(
        f"MATCH (r:Relation {{name: $rel_name}})"
        f" MATCH (b:{object_type} {{name: $obj}})"
        " MERGE (r)-[:CONTEXT_OF]->(b)",
        rel_name=rel_node_name,
        obj=obj,
    )


def upsert_hyperedge(session: Any, hyperedge: Hyperedge, note_title: str) -> None:
    """Upsert HyperEdge Relation-node + INVOLVES edges (Phase 10C — HyperGraphRAG).

    Neo4j biểu diễn hyperedge:
    (:Relation {name, context, note})-[:INVOLVES]->(:Entity1)
    (:Relation)-[:INVOLVES]->(:Entity2)
    (:Relation)-[:INVOLVES]->(:Entity3)

    Idempotent: MERGE theo hyperedge.name + note_title.
    """
    if not hyperedge.is_valid:
        return

    rel_name = f"{note_title}::{hyperedge.name}"
    session.run(
        "MERGE (r:Relation {name: $name})"
        " SET r.context = $context, r.source_note = $note,"
        "     r.hyperedge = true",
        name=rel_name,
        context=hyperedge.context,
        note=note_title,
    )
    for entity_name in hyperedge.entities:
        if entity_name.strip():
            # Upsert entity node (type unknown → use Concept as default)
            session.run(
                "MERGE (e:Concept {name: $name})",
                name=entity_name.strip(),
            )
            session.run(
                "MATCH (r:Relation {name: $rel_name})"
                " MATCH (e:Concept {name: $entity})"
                " MERGE (r)-[:INVOLVES]->(e)",
                rel_name=rel_name,
                entity=entity_name.strip(),
            )


def ensure_heterogeneous_constraints(session: Any) -> None:
    """Thêm constraints cho NodeRAG node types mới (Phase 9C). Idempotent."""
    for label in ("Relation", "Attribute"):
        session.run(
            f"CREATE CONSTRAINT IF NOT EXISTS FOR (n:{label}) REQUIRE n.name IS UNIQUE"
        )


def node_count(session: Any) -> int:
    result = session.run(
        "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $types) RETURN count(n) AS c",
        types=list(ENTITY_NODE_TYPES),  # chỉ đếm entity nodes, không đếm Chunk/Relation
    ).single()
    return int(result["c"]) if result else 0


def rel_count(session: Any) -> int:
    result = session.run(
        "MATCH ()-[r]->() WHERE type(r) IN $types RETURN count(r) AS c",
        types=list(ALLOWED_REL_TYPES),
    ).single()
    return int(result["c"]) if result else 0


def existing_note_titles(session: Any) -> set[str]:
    """Tên (title) của mọi :Note hiện có trong graph."""
    rows = session.run("MATCH (n:Note) RETURN n.name AS name").data()
    return {r["name"] for r in rows if r.get("name")}


def prune_orphan_notes(session: Any, vault_titles: set[str]) -> int:
    """Xoá :Note mồ côi (title không còn trong vault). Trả về số node đã xoá.

    Idempotent: chạy lại khi vault không đổi → xoá 0 node.
    """
    result = session.run(
        "MATCH (n:Note) WHERE NOT n.name IN $keep"
        " WITH collect(n) AS orphans, count(n) AS deleted"
        " FOREACH (x IN orphans | DETACH DELETE x)"
        " RETURN deleted",
        keep=list(vault_titles),
    ).single()
    return int(result["deleted"]) if result else 0
