"""Phase 6 — Antigravity MCP Server Bridge.

MCP (Model Context Protocol) server that exposes Second Brain as tools for Antigravity.
Antigravity acts as the "Brain" (reasoning, LLM calls), this server is the
"Brawn" (tools) + "Memory" (graph/vault).

Tools exposed:
- read_brain(query, depth) → Search graph + vector, return context
- reflect_to_brain(content, note_path?) → Write/update note in Obsidian
- save_learning(question, answer, tags?) → Lưu Q&A thành Learning Note
- search_graph(entity) → Local entity search (1-hop)
- list_notes(folder) → List notes in folder
- get_contradiction_pairs() → List all contradictions

Communication: JSON-RPC over stdio (no Internet, no API key needed for local connection)
"""

from __future__ import annotations

import json
import logging
import sys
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

            # MCP Protocol: initialize
            if method == "initialize":
                return MCPResponse(
                    result={
                        "protocolVersion": "2024-11-05",
                        "capabilities": {
                            "tools": {}
                        },
                        "serverInfo": {
                            "name": "secondbrain",
                            "version": "1.0.0"
                        }
                    },
                    id=request.id,
                )

            # MCP Protocol: initialized (confirmation)
            if method == "initialized":
                return MCPResponse(result={}, id=request.id)

            # MCP Protocol: tools/list
            if method == "tools/list":
                return MCPResponse(
                    result={
                        "tools": [
                            {
                                "name": "read_brain",
                                "description": "Search brain: vector + graph context",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "query": {
                                            "type": "string",
                                            "description": "Search query"
                                        },
                                        "depth": {
                                            "type": "integer",
                                            "description": "Graph hops (1-2)",
                                            "default": 1
                                        }
                                    },
                                    "required": ["query"]
                                }
                            },
                            {
                                "name": "reflect_to_brain",
                                "description": "Write/update note to Obsidian vault",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "content": {
                                            "type": "string",
                                            "description": "Markdown with YAML frontmatter"
                                        },
                                        "note_path": {
                                            "type": "string",
                                            "description": "Path (default: 00_Inbox/)"
                                        }
                                    },
                                    "required": ["content"]
                                }
                            },
                            {
                                "name": "save_learning",
                                "description": (
                                    "Lưu Q&A / kiến thức vào vault thành Learning Note. "
                                    "Gọi sau khi trả lời câu hỏi technical/học thuật để "
                                    "kiến thức không bị mất."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "question": {
                                            "type": "string",
                                            "description": "Câu hỏi của người dùng"
                                        },
                                        "answer": {
                                            "type": "string",
                                            "description": "Câu trả lời markdown"
                                        },
                                        "tags": {
                                            "type": "array",
                                            "items": {"type": "string"},
                                            "description": "Tags, vd [\"domain/ai\"]"
                                        },
                                        "title": {
                                            "type": "string",
                                            "description": "Tiêu đề (tự suy từ question nếu bỏ)"
                                        }
                                    },
                                    "required": ["question", "answer"]
                                }
                            },
                            {
                                "name": "search_graph",
                                "description": "Find 1-hop neighbors in graph",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "entity": {
                                            "type": "string",
                                            "description": "Entity name"
                                        }
                                    },
                                    "required": ["entity"]
                                }
                            },
                            {
                                "name": "list_notes",
                                "description": "List notes in folder",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "folder": {
                                            "type": "string",
                                            "description": "Folder path"
                                        }
                                    },
                                    "required": ["folder"]
                                }
                            },
                            {
                                "name": "get_contradiction_pairs",
                                "description": "Get all contradictions",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {}
                                }
                            },
                            {
                                "name": "build_graph",
                                "description": (
                                    "Extract semantic triples from all vault notes "
                                    "and upsert into Neo4j. Call after reflect_to_brain "
                                    "or when user asks to rebuild knowledge graph."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "folder": {
                                            "type": "string",
                                            "description": (
                                                "Folder to index (default: all vault). "
                                                "e.g. '00_Inbox', '_Atomic'"
                                            )
                                        }
                                    }
                                }
                            },
                            {
                                "name": "get_persona_context",
                                "description": (
                                    "Phase 13: Get persona system prompt for the vault owner. "
                                    "Returns empty string if no persona profile exists. "
                                    "Inject this into your system prompt for personalized answers."
                                ),
                                "inputSchema": {"type": "object", "properties": {}}
                            },
                            {
                                "name": "rebuild_persona",
                                "description": (
                                    "Phase 13: Rebuild persona profile from vault notes. "
                                    "Saves to _Meta/Persona_Profile.md. LLM-intensive."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "owner_name": {
                                            "type": "string",
                                            "description": "Name of vault owner"
                                        }
                                    }
                                }
                            },
                            {
                                "name": "filter_note",
                                "description": (
                                    "Phase 12: Classify note chunks as signal/boilerplate/noise. "
                                    "Returns kept vs dropped counts. "
                                    "Call before build_graph to reduce graph noise."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "note_path": {
                                            "type": "string",
                                            "description": "Relative path to note in vault"
                                        }
                                    },
                                    "required": ["note_path"]
                                }
                            },
                            {
                                "name": "generate_canvas",
                                "description": (
                                    "Generate Obsidian Canvas files from Neo4j communities. "
                                    "Each community becomes a visual .canvas file in "
                                    "vault/_Meta/Maps/. Run after build_graph + communities."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "community_id": {
                                            "type": "integer",
                                            "description": "Community ID (omit for all)"
                                        }
                                    }
                                }
                            },
                            {
                                "name": "capture_from_url",
                                "description": (
                                    "Phase 17: Fetch a web page, strip HTML, run noise gate, "
                                    "and save as a note in 00_Inbox/. Call when the user is "
                                    "reading a URL they want to remember."
                                ),
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "url": {
                                            "type": "string",
                                            "description": "URL of the web page to capture"
                                        }
                                    },
                                    "required": ["url"]
                                }
                            }
                        ]
                    },
                    id=request.id,
                )

            # MCP Protocol: tools/call
            if method == "tools/call":
                tool_name = params.get("name")
                tool_args = params.get("arguments", {})

                if tool_name == "read_brain":
                    result = self.read_brain(
                        tool_args.get("query"),
                        tool_args.get("depth", 1)
                    )
                elif tool_name == "reflect_to_brain":
                    result = self.reflect_to_brain(
                        tool_args.get("content"),
                        tool_args.get("note_path")
                    )
                elif tool_name == "save_learning":
                    result = self.save_learning(
                        question=tool_args.get("question", ""),
                        answer=tool_args.get("answer", ""),
                        tags=tool_args.get("tags"),
                        title=tool_args.get("title"),
                    )
                elif tool_name == "search_graph":
                    result = self.search_graph(tool_args.get("entity"))
                elif tool_name == "list_notes":
                    result = self.list_notes(tool_args.get("folder"))
                elif tool_name == "get_contradiction_pairs":
                    result = self.get_contradiction_pairs()
                elif tool_name == "build_graph":
                    result = self.build_graph(tool_args.get("folder"))
                elif tool_name == "get_persona_context":
                    result = self.get_persona_context()
                elif tool_name == "rebuild_persona":
                    result = self.rebuild_persona(tool_args.get("owner_name", "the user"))
                elif tool_name == "filter_note":
                    result = self.filter_note(tool_args.get("note_path"))
                elif tool_name == "generate_canvas":
                    result = self.generate_canvas(tool_args.get("community_id"))
                elif tool_name == "capture_from_url":
                    result = self.capture_from_url(tool_args.get("url"))
                else:
                    return MCPResponse(
                        error={"code": -32601, "message": f"Tool not found: {tool_name}"},
                        id=request.id,
                    )
                return MCPResponse(result=result, id=request.id)

            # Legacy method dispatch (for direct calls)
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
            from . import vault_io
            from .linking import find_related

            notes = list(vault_io.iter_notes(self.vault_path))

            # Find notes by vector similarity
            best_match = None
            for n in notes:
                if query.lower() in n.title.lower():
                    best_match = n
                    break

            if best_match:
                related = find_related(best_match, self.vault_path)
                context.append(f"# {best_match.title}\n\n{best_match.body[:500]}")
                entities.append(best_match.title)
                for r in related[:depth]:
                    context.append(f"## Related: {r.note.title} (cosine: {r.similarity:.3f})")
                    entities.append(r.note.title)

                # Phase 16A: reinforce — note được truy cập → bump access_count + strength
                from .config import get_settings
                if get_settings().decay_enabled:
                    try:
                        from .decay import reinforce
                        reinforce(best_match.path)
                    except Exception as e:
                        logger.debug(f"reinforce skipped: {e}")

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
        """Write/update note in Obsidian vault. Zero LLM calls — no token cost.

        Graph indexing is deferred: call build_graph() explicitly when needed.
        This keeps reflect_to_brain() cheap (just file I/O).

        Args:
            content: Note markdown content (with frontmatter)
            note_path: Optional path; if None, creates in 00_Inbox/ with timestamp

        Returns:
            dict: path, status (created/updated), obsidian_uri (click to open)
        """
        import urllib.parse
        from datetime import datetime

        try:
            if note_path is None:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
                note_path = self.vault_path / "00_Inbox" / f"auto_{timestamp}.md"
            else:
                note_path = self.vault_path / note_path

            note_path.parent.mkdir(parents=True, exist_ok=True)
            status = "created" if not note_path.exists() else "updated"
            note_path.write_text(content, encoding="utf-8")

            rel = str(note_path.relative_to(self.vault_path)).replace("\\", "/")
            vault_name = self.vault_path.name
            obsidian_uri = (
                f"obsidian://open?vault={urllib.parse.quote(vault_name)}"
                f"&file={urllib.parse.quote(rel)}"
            )

            logger.info(f"Reflected to brain: {rel}")
            return {
                "path": rel,
                "status": status,
                "obsidian_uri": obsidian_uri,
            }

        except Exception as e:
            logger.error(f"reflect_to_brain error: {e}")
            raise

    def _auto_index_note(self, note_path: Path) -> dict:
        """Index single note into Neo4j (no LLM — just upsert :Note node).

        Triples extraction (LLM) is deferred to build_graph().
        """
        try:
            from . import vault_io
            from .graph import ensure_constraints, upsert_note

            note = vault_io.load_note(note_path)
            session = self._get_graph_session()

            if session is None:
                return {"status": "skipped", "reason": "Neo4j offline"}

            ensure_constraints(session)
            upsert_note(session, note)
            logger.info(f"Note node upserted: {note.title} (triples deferred to build_graph)")
            return {"status": "indexed", "note": note.title}

        except Exception as e:
            logger.warning(f"Auto-index failed (non-fatal): {e}")
            return {"status": "failed", "reason": str(e)}

    def save_learning(
        self,
        question: str,
        answer: str,
        tags: list[str] | None = None,
        title: str | None = None,
    ) -> dict:
        """Lưu Q&A thành Learning Note chuẩn schema vào 00_Inbox/.

        Tự động gọi sau khi trả lời câu hỏi học thuật/technical để kiến thức
        không bị mất sau khi đóng hội thoại.
        """
        from datetime import date

        today = date.today().isoformat()

        # Suy title từ question nếu không truyền vào
        if not title:
            first_line = question.strip().splitlines()[0][:80]
            title = first_line if first_line else "Learning Note"

        # Tags mặc định nếu không truyền
        resolved_tags = tags or ["type/learning"]
        if "type/learning" not in resolved_tags:
            resolved_tags = ["type/learning"] + resolved_tags
        tag_str = ", ".join(resolved_tags)

        content = "\n".join([
            "---",
            f"created: {today}",
            f"tags: [{tag_str}]",
            "status: draft",
            "confidence: medium",
            "---",
            "",
            f"# {title}",
            "",
            "## Câu hỏi",
            "",
            question.strip(),
            "",
            "## Kiến thức",
            "",
            answer.strip(),
            "",
        ])

        # ASCII slug cho tên file — tránh encoding bug Windows với Vietnamese
        import re
        import unicodedata

        ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
        slug = re.sub(r"[^\w\s-]", "", ascii_title).strip()
        slug = re.sub(r"\s+", "_", slug)[:50] or "learning"
        note_path = f"00_Inbox/{today}_{slug}.md"

        result = self.reflect_to_brain(content=content, note_path=note_path)
        result["title"] = title
        return result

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

    def build_graph(self, folder: str | None = None) -> dict:
        """Extract triples from vault and upsert into Neo4j.

        Called by Antigravity when user asks to rebuild knowledge graph,
        or automatically after a batch of reflect_to_brain() calls.
        Uses Antigravity's LLM (via ANTIGRAVITY_MCP_MODE=true) for extraction.

        Args:
            folder: Optional sub-folder to limit scope (e.g. "00_Inbox")

        Returns:
            dict with notes, triples counts and any errors
        """
        from . import vault_io
        from .config import get_settings
        from .extract import extract_triples
        from .graph import (
            detect_insert_conflicts,
            ensure_constraints,
            prune_orphan_notes,
            upsert_chunk,
            upsert_note,
            upsert_triple,
        )

        session = self._get_graph_session()
        if not session:
            return {"status": "skipped", "reason": "Neo4j offline"}

        settings = get_settings()
        target = self.vault_path / folder if folder else self.vault_path
        notes = list(vault_io.iter_notes(target))

        if not notes:
            return {"status": "skipped", "reason": f"No notes in {target}"}

        ensure_constraints(session)
        total_triples = 0
        total_chunks = 0
        new_entities: list[str] = []
        errors = []

        for note in notes:
            upsert_note(session, note)
            # Upsert chunk nodes (Phase 9A — NodeRAG granularity)
            try:
                for chunk in vault_io.extract_chunks(note):
                    upsert_chunk(session, chunk)
                    total_chunks += 1
            except Exception as e:
                errors.append(f"{note.title} [chunks]: {e}")
            # Extract semantic triples (Phase 18: valid_from = note created date)
            try:
                valid_from = str(note.meta.get("created", "")) or None
                triples = extract_triples(note)
                for t in triples:
                    upsert_triple(session, t, note.title, valid_from=valid_from)
                    new_entities.extend([t.subject, t.object_])
                total_triples += len(triples)
            except Exception as e:
                errors.append(f"{note.title}: {e}")

        # Phase 16B: real-time conflict detection (suggest-only)
        conflicts: list[dict] = []
        if settings.conflict_detect_on_insert and new_entities:
            try:
                conflicts = detect_insert_conflicts(session, new_entities)
            except Exception as e:
                logger.warning(f"conflict detection failed: {e}")

        # Prune orphan nodes if full vault rebuild
        pruned = 0
        if not folder:
            pruned = prune_orphan_notes(session, {n.title for n in notes})

        logger.info(
            f"build_graph: {len(notes)} notes, {total_chunks} chunks,"
            f" {total_triples} triples"
            f"{f', {pruned} pruned' if pruned else ''}"
            f"{f', {len(conflicts)} conflicts' if conflicts else ''}"
        )
        return {
            "status": "done",
            "notes": len(notes),
            "chunks": total_chunks,
            "triples": total_triples,
            "pruned": pruned,
            "conflicts": conflicts,
            "errors": errors,
        }

    def get_persona_context(self) -> dict:
        """Phase 13: Load persona profile → return system prompt string."""
        try:
            from .persona import load_persona

            profile = load_persona(self.vault_path)
            if not profile:
                return {"persona_context": "", "available": False}
            return {
                "persona_context": profile.to_system_prompt(),
                "available": True,
                "owner": profile.owner_name,
                "source_note_count": profile.source_note_count,
            }
        except Exception as e:
            logger.warning(f"get_persona_context error: {e}")
            return {"persona_context": "", "available": False}

    def rebuild_persona(self, owner_name: str = "the user") -> dict:
        """Phase 13: Rebuild persona by scanning vault. LLM-intensive — call sparingly."""
        try:
            from .persona import build_persona

            profile = build_persona(self.vault_path, save=True, owner_name=owner_name)
            return {
                "status": "done",
                "owner": profile.owner_name,
                "source_note_count": profile.source_note_count,
                "expertise_domains": profile.expertise_domains,
            }
        except Exception as e:
            logger.error(f"rebuild_persona error: {e}")
            return {"status": "error", "reason": str(e)}

    def filter_note(self, note_path: str) -> dict:
        """Phase 12: Classify and filter note chunks for noise (Memory Gate).

        Args:
            note_path: Relative path to note in vault

        Returns:
            dict with kept/dropped chunk counts and noise_summary
        """
        try:
            from . import vault_io
            from .noise_filter import filter_note_chunks

            full_path = self.vault_path / note_path
            if not full_path.exists():
                return {"status": "error", "reason": f"Note not found: {note_path}"}

            note = vault_io.load_note(full_path)
            chunks = vault_io.extract_chunks(note)
            if not chunks:
                return {"status": "done", "total": 0, "kept": 0, "dropped": 0}

            kept, noise_summary = filter_note_chunks(note, chunks)
            return {
                "status": "done",
                "total": len(chunks),
                "kept": len(kept),
                "dropped": len(chunks) - len(kept),
                "noise_summary": noise_summary or None,
            }
        except Exception as e:
            logger.error(f"filter_note error: {e}")
            return {"status": "error", "reason": str(e)}

    def capture_from_url(self, url: str) -> dict:
        """Phase 17: Fetch URL → strip HTML → noise gate → save note in 00_Inbox/."""
        try:
            from .capture import capture_from_url as _capture

            result = _capture(url, self.vault_path, save=True)
            return {
                "status": "done",
                "title": result.title,
                "path": result.saved_path,
                "source": result.source,
            }
        except Exception as e:
            logger.error(f"capture_from_url error: {e}")
            return {"status": "error", "reason": str(e)}

    def generate_canvas(self, community_id: int | None = None) -> dict:
        """Generate Obsidian Canvas files from Neo4j communities (Phase 9B).

        Args:
            community_id: Specific community ID, or None for all communities

        Returns:
            dict with generated canvas paths
        """
        from .canvas import generate_all_canvases, generate_single_canvas

        session = self._get_graph_session()
        if not session:
            return {"status": "skipped", "reason": "Neo4j offline"}

        if community_id is not None:
            out = generate_single_canvas(session, community_id, self.vault_path)
            if out:
                return {"status": "done", "canvas": str(out), "count": 1}
            return {"status": "not_found", "community_id": community_id}

        paths = generate_all_canvases(session, self.vault_path)
        return {
            "status": "done",
            "count": len(paths),
            "canvases": [str(p) for p in paths],
        }

    def run(self):
        """Run MCP server loop (stdio-based JSON-RPC)."""
        # Force UTF-8 on Windows — default cp1252 mangles Vietnamese/emoji in JSON
        stdin = open(sys.stdin.fileno(), encoding="utf-8", closefd=False)
        stdout = open(sys.stdout.fileno(), "w", encoding="utf-8", closefd=False)

        logger.info("MCP Server started. Listening on stdin (utf-8)...")

        for line in stdin:
            line = line.strip()
            if not line:
                continue

            try:
                data = json.loads(line)
                request = MCPRequest(**data)
                response = self.handle_request(request)
                stdout.write(response.to_json() + "\n")
                stdout.flush()
            except json.JSONDecodeError:
                logger.error(f"Invalid JSON: {line}")
                response = MCPResponse(
                    error={"code": -32700, "message": "Parse error"},
                    id=None,
                )
                stdout.write(response.to_json() + "\n")
                stdout.flush()
            except Exception as e:
                logger.exception(f"Unexpected error: {e}")


def main():
    """CLI entry point."""
    import os

    # Mark that we're running under Antigravity MCP
    # This tells llm.py to use Antigravity's LLM integration
    os.environ["ANTIGRAVITY_MCP_MODE"] = "true"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
    )

    from .config import get_settings

    vault = get_settings().vault_path
    logger.info("=" * 60)
    logger.info("🧠 Second Brain MCP Server — Antigravity Integration")
    logger.info("=" * 60)
    logger.info(f"Vault: {vault}")
    logger.info("LLM: Antigravity (primary) → Ollama (fallback)")
    logger.info("=" * 60)

    server = MCPServer(vault)
    server.run()


if __name__ == "__main__":
    main()
