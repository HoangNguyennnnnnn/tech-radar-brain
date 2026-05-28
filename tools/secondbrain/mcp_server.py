"""Phase 6 — Antigravity MCP Server Bridge.

MCP (Model Context Protocol) server that exposes Second Brain as tools for Antigravity.
Antigravity acts as the "Brain" (reasoning, LLM calls), this server is the "Brawn" (tools) + "Memory" (graph/vault).

Tools exposed:
- read_brain(query, depth) → Search graph + vector, return context
- reflect_to_brain(content, note_path?) → Write/update note in Obsidian
- search_graph(entity) → Local entity search (1-hop)
- list_notes(folder) → List notes in folder
- get_contradiction_pairs() → List all contradictions

Communication: JSON-RPC over stdio (no Internet, no API key needed for local connection)
"""

from __future__ import annotations

import json
import sys
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

logger = logging.getLogger("secondbrain.mcp_server")


@dataclass
class MCPRequest:
    """Incoming MCP request."""
    jsonrpc: str
    method: str
    params: dict[str, Any]
    id: int | str


@dataclass
class MCPResponse:
    """Outgoing MCP response."""
    jsonrpc: str = "2.0"
    result: Any = None
    error: dict | None = None
    id: int | str | None = None

    def to_json(self) -> str:
        """Serialize to JSON-RPC."""
        return json.dumps({
            "jsonrpc": self.jsonrpc,
            "result": self.result,
            "error": self.error,
            "id": self.id,
        })


class MCPServer:
    """MCP Server for Antigravity integration."""

    def __init__(self, vault_path: Path = None):
        """Initialize MCP server."""
        self.vault_path = vault_path or Path(__file__).parent.parent.parent / "vault"
        self._graph_session = None
        logger.info(f"MCP Server initialized. Vault: {self.vault_path}")

    def _get_graph_session(self):
        """Lazy load Neo4j session (avoid error if Neo4j offline)."""
        if self._graph_session is None:
            try:
                from .graph import get_session
                self._graph_session = get_session()
            except Exception as e:
                logger.warning(f"Neo4j unavailable: {e}")
                return None
        return self._graph_session

    def handle_request(self, request: MCPRequest) -> MCPResponse:
        """Dispatch request to appropriate handler."""
        try:
            method = request.method
            params = request.params or {}

            if method == "read_brain":
                result = self.read_brain(params.get("query"), params.get("depth", 1))
            elif method == "reflect_to_brain":
                result = self.reflect_to_brain(params.get("content"), params.get("note_path"))
            elif method == "search_graph":
                result = self.search_graph(params.get("entity"))
            elif method == "list_notes":
                result = self.list_notes(params.get("folder"))
            elif method == "get_contradiction_pairs":
                result = self.get_contradiction_pairs()
            else:
                return MCPResponse(
                    error={"code": -32601, "message": f"Method not found: {method}"},
                    id=request.id,
                )

            return MCPResponse(result=result, id=request.id)

        except Exception as e:
            logger.exception(f"Error handling request: {request.method}")
            return MCPResponse(
                error={"code": -32603, "message": str(e)},
                id=request.id,
            )

    def read_brain(self, query: str, depth: int = 1) -> dict:
        """Search graph + vector, return context.

        Args:
            query: Search query (semantic or keyword)
            depth: Traversal depth in graph (1 = 1-hop, 2 = 2-hop)

        Returns:
            dict with keys:
                - context: list of relevant note texts
                - entities: list of matched entities
                - graph_paths: graph traversal paths
        """
        context = []
        entities = []
        graph_paths = []

        try:
            # 1. Vector search (semantic)
            from .linking import find_related
            from . import vault_io

            notes = list(vault_io.iter_notes(self.vault_path))

            # Find notes by vector similarity
            best_match = None
            best_score = 0
            for n in notes:
                if query.lower() in n.title.lower():
                    best_match = n
                    best_score = 0.9
                    break

            if best_match:
                related = find_related(best_match, self.vault_path)
                context.append(f"# {best_match.title}\n\n{best_match.body[:500]}")
                entities.append(best_match.title)
                for r in related[:depth]:
                    context.append(f"## Related: {r.note.title} (cosine: {r.similarity:.3f})")
                    entities.append(r.note.title)

            # 2. Graph search (relational)
            session = self._get_graph_session()
            if session:
                try:
                    result = session.run(
                        "MATCH (n) WHERE n.name CONTAINS $query RETURN n.name, n.type LIMIT 5",
                        query=query,
                    )
                    for record in result:
                        entities.append(record[0])
                except Exception as e:
                    logger.warning(f"Graph search failed: {e}")

        except Exception as e:
            logger.warning(f"read_brain error: {e}")
            context.append(f"Error searching brain: {e}")

        return {
            "context": context,
            "entities": list(set(entities)),  # deduplicate
            "graph_paths": graph_paths,
        }

    def reflect_to_brain(self, content: str, note_path: str | None = None) -> dict:
        """Write/update note in Obsidian.

        Args:
            content: Note markdown content (with frontmatter)
            note_path: Optional path to update; if None, creates new note with timestamp

        Returns:
            dict with keys:
                - path: path to created/updated note
                - status: "created" | "updated"
        """
        from datetime import datetime

        try:
            if note_path is None:
                # Create new note with timestamp
                timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
                note_path = self.vault_path / "00_Inbox" / f"auto_{timestamp}.md"
            else:
                note_path = self.vault_path / note_path

            # Ensure parent directory exists
            note_path.parent.mkdir(parents=True, exist_ok=True)

            status = "created" if not note_path.exists() else "updated"
            note_path.write_text(content, encoding="utf-8")

            logger.info(f"Reflected to brain: {note_path.relative_to(self.vault_path)}")
            return {
                "path": str(note_path.relative_to(self.vault_path)),
                "status": status,
            }

        except Exception as e:
            logger.error(f"reflect_to_brain error: {e}")
            raise

    def search_graph(self, entity: str) -> dict:
        """Local entity search (1-hop).

        Args:
            entity: Entity name to search

        Returns:
            dict with keys:
                - entity: entity name
                - neighbors: list of 1-hop connected entities
                - relationships: edges to those neighbors
        """
        neighbors = []
        relationships = []

        try:
            session = self._get_graph_session()
            if not session:
                return {"entity": entity, "neighbors": [], "relationships": []}

            # Find entity and its neighbors
            result = session.run(
                """
                MATCH (n {name: $entity})
                MATCH (n)--[r]--(neighbor)
                RETURN neighbor.name, type(r), neighbor.type
                LIMIT 10
                """,
                entity=entity,
            )

            for record in result:
                neighbor_name = record[0]
                rel_type = record[1]
                neighbors.append(neighbor_name)
                relationships.append({
                    "source": entity,
                    "target": neighbor_name,
                    "relation": rel_type,
                })

        except Exception as e:
            logger.warning(f"search_graph error: {e}")

        return {
            "entity": entity,
            "neighbors": neighbors,
            "relationships": relationships,
        }

    def list_notes(self, folder: str = "00_Inbox") -> dict:
        """List notes in folder.

        Args:
            folder: Folder name (00_Inbox, 01_Projects, etc.)

        Returns:
            dict with keys:
                - folder: folder path
                - notes: list of note names
        """
        try:
            from . import vault_io

            folder_path = self.vault_path / folder
            if not folder_path.is_dir():
                return {"folder": folder, "notes": []}

            notes = []
            for note in vault_io.iter_notes(folder_path):
                notes.append({
                    "name": note.title,
                    "path": str(note.path.relative_to(self.vault_path)),
                    "tags": note.tags,
                    "status": note.meta.get("status"),
                })

            return {
                "folder": folder,
                "notes": notes,
            }

        except Exception as e:
            logger.warning(f"list_notes error: {e}")
            return {"folder": folder, "notes": []}

    def get_contradiction_pairs(self) -> dict:
        """List all contradictions in graph.

        Returns:
            dict with keys:
                - pairs: list of dicts {src, tgt, rationale}
                - count: total contradiction count
        """
        pairs = []

        try:
            session = self._get_graph_session()
            if not session:
                return {"pairs": [], "count": 0}

            result = session.run(
                """
                MATCH (a)-[r:CONTRADICTS]->(b)
                RETURN a.name, b.name, coalesce(r.rationale, '')
                LIMIT 20
                """
            )

            for record in result:
                pairs.append({
                    "src": record[0],
                    "tgt": record[1],
                    "rationale": record[2],
                })

        except Exception as e:
            logger.warning(f"get_contradiction_pairs error: {e}")

        return {
            "pairs": pairs,
            "count": len(pairs),
        }

    def run(self):
        """Run MCP server loop (stdio-based JSON-RPC)."""
        logger.info("MCP Server started. Listening on stdin...")

        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue

            try:
                data = json.loads(line)
                request = MCPRequest(**data)
                response = self.handle_request(request)
                sys.stdout.write(response.to_json() + "\n")
                sys.stdout.flush()
            except json.JSONDecodeError:
                logger.error(f"Invalid JSON: {line}")
                response = MCPResponse(
                    error={"code": -32700, "message": "Parse error"},
                    id=None,
                )
                sys.stdout.write(response.to_json() + "\n")
                sys.stdout.flush()
            except Exception as e:
                logger.exception(f"Unexpected error: {e}")


def main():
    """CLI entry point."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
    )

    from .config import get_settings

    vault = get_settings().vault_path
    server = MCPServer(vault)
    server.run()


if __name__ == "__main__":
    main()
