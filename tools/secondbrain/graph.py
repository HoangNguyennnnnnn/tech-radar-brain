"""Phase 3 — Upsert Note nodes và triples vào Neo4j (idempotent via MERGE).

Lưu ý bảo mật: các label/relation type trong f-string Cypher đều được validate
trước bằng ALLOWED_NODE_TYPES / ALLOWED_REL_TYPES — không bao giờ đến từ input người dùng thô.
"""

from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager
from typing import Any

from .config import get_settings
from .extract import ALLOWED_NODE_TYPES, ALLOWED_REL_TYPES, Triple
from .vault_io import Note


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


def upsert_note(session: Any, note: Note) -> None:
    session.run(
        "MERGE (n:Note {name: $title}) SET n.path = $path, n.tags = $tags, n.created = $created",
        title=note.title,
        path=str(note.path),
        tags=note.tags,
        created=str(note.meta.get("created", "")),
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


def node_count(session: Any) -> int:
    result = session.run(
        "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $types) RETURN count(n) AS c",
        types=list(ALLOWED_NODE_TYPES),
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
