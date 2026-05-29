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
        self._graph_driver = None
        logger.info(f"MCP Server initialized. Vault: {self.vault_path}")

    def _get_graph_session(self):
        """Lazy connect Neo4j session, giữ sống suốt vòng đời server.

        get_session() trong graph.py là @contextmanager (dành cho CLI dùng `with`).
        Server sống lâu nên ta tạo driver + session trực tiếp và giữ lại, đóng khi
        shutdown. Trả None nếu Neo4j offline (graceful degrade).
        """
        if self._graph_session is None:
            try:
                from neo4j import GraphDatabase

                from .config import get_settings

                s = get_settings()
                self._graph_driver = GraphDatabase.driver(
                    s.neo4j_uri, auth=(s.neo4j_user, s.neo4j_password)
                )
                self._graph_session = self._graph_driver.session()
                # Verify kết nối thật sự (driver tạo lazy, chưa connect)
                self._graph_session.run("RETURN 1")
            except Exception as e:
                logger.warning(f"Neo4j unavailable: {e}")
                self._graph_session = None
                if self._graph_driver is not None:
                    try:
                        self._graph_driver.close()
                    except Exception:
                        pass
                    self._graph_driver = None
                return None
        return self._graph_session

    def close(self):
        """Đóng Neo4j session + driver khi shutdown."""
        for obj in (self._graph_session, self._graph_driver):
            if obj is not None:
                try:
                    obj.close()
                except Exception:
                    pass
        self._graph_session = None
        self._graph_driver = None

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
                                    "Build knowledge graph in Neo4j. links_only=true → "
                                    "Obsidian-style wikilink graph, ZERO LLM cost, instant "
                                    "(prefer this). links_only=false → also extract semantic "
                                    "triples via LLM (expensive, for deep multi-hop Q&A)."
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
                                        },
                                        "links_only": {
                                            "type": "boolean",
                                            "description": (
                                                "True = wikilink graph only, no LLM "
                                                "(cheap). Default false."
                                            ),
                                            "default": False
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
                    result = self.build_graph(
                        tool_args.get("folder"),
                        links_only=tool_args.get("links_only", False),
                    )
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
                # MCP spec: tools/call trả về CallToolResult với `content` array.
                # Bọc dict kết quả thành text JSON để client (Claude/Antigravity) đọc đúng.
                return MCPResponse(
                    result={
                        "content": [
                            {"type": "text", "text": json.dumps(result, ensure_ascii=False)}
                        ]
                    },
                    id=request.id,
                )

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
        top_k = max(depth + 2, 3)

        try:
            from . import vault_io

            notes = list(vault_io.iter_notes(self.vault_path))

            # 1. Semantic search: embed query + rank toàn vault theo cosine.
            #    Fallback sang keyword scoring nếu embedding chưa cài / lỗi.
            ranked = self._rank_notes(query, notes, top_k)

            for note, score in ranked:
                snippet = note.body[:600].strip()
                context.append(f"# {note.title} (score: {score:.3f})\n\n{snippet}")
                entities.append(note.title)

            # Phase 16A: reinforce note khớp nhất → bump access_count + strength
            if ranked:
                from .config import get_settings
                if get_settings().decay_enabled:
                    try:
                        from .decay import reinforce
                        reinforce(ranked[0][0].path)
                    except Exception as e:
                        logger.debug(f"reinforce skipped: {e}")

            # 2. Graph search (relational) — bổ sung entity từ Neo4j nếu có
            session = self._get_graph_session()
            if session:
                try:
                    result = session.run(
                        "MATCH (n) WHERE toLower(n.name) CONTAINS toLower($query) "
                        "RETURN n.name AS name LIMIT 5",
                        query=query,
                    )
                    for record in result:
                        entities.append(record["name"])
                except Exception as e:
                    logger.warning(f"Graph search failed: {e}")

        except Exception as e:
            logger.warning(f"read_brain error: {e}")
            context.append(f"Error searching brain: {e}")

        return {
            "context": context,
            "entities": list(dict.fromkeys(entities)),  # dedupe, giữ thứ tự
            "graph_paths": graph_paths,
            "found": len(context) > 0,
        }

    def _rank_notes(self, query: str, notes: list, top_k: int) -> list[tuple]:
        """Rank notes theo độ liên quan với query.

        Ưu tiên cosine embedding; fallback keyword overlap nếu embedding lỗi.
        Trả về list[(Note, score)] sắp xếp giảm dần, đã lọc score > 0.
        """
        if not notes:
            return []

        # Thử semantic (embedding)
        try:
            from . import embeddings

            texts = [query] + [f"{n.title}\n{n.body[:500]}" for n in notes]
            vecs = embeddings.embed(texts)
            q_vec, note_vecs = vecs[0], vecs[1:]
            scored = [
                (n, embeddings.cosine(q_vec, v))
                for n, v in zip(notes, note_vecs, strict=False)
            ]
            scored.sort(key=lambda x: x[1], reverse=True)
            from .config import get_settings
            threshold = get_settings().cosine_threshold * 0.6  # nới lỏng cho recall
            hits = [(n, s) for n, s in scored if s >= threshold]
            return hits[:top_k] if hits else scored[:1]  # luôn trả ít nhất 1
        except Exception as e:
            logger.debug(f"embedding rank failed, fallback keyword: {e}")

        # Fallback: keyword overlap (BM25-lite)
        q_terms = {t for t in query.lower().split() if len(t) > 2}
        scored = []
        for n in notes:
            haystack = f"{n.title} {n.body}".lower()
            overlap = sum(1 for t in q_terms if t in haystack)
            if overlap:
                scored.append((n, overlap / max(len(q_terms), 1)))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]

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

        # Phase 20: tự gắn [[wikilink]] tới note liên quan (embedding local, 0 LLM)
        # → graph tự dựng kiểu Obsidian khi chạy build_graph(links_only).
        try:
            linked = self._inject_related_links(self.vault_path / note_path)
            result["linked_to"] = linked
        except Exception as e:
            logger.debug(f"auto-link skipped: {e}")

        return result

    def _inject_related_links(self, note_path: Path, max_links: int = 5) -> list[str]:
        """Phase 20: thêm mục '## Liên quan' với [[wikilink]] tới note giống nhất.

        Dùng cosine embedding (local, miễn phí). Chỉ link match 'strong'.
        Idempotent: nếu đã có mục Liên quan thì bỏ qua. Trả về list title đã link.
        """
        from . import vault_io
        from .linking import find_related

        note = vault_io.load_note(note_path)
        if "## Liên quan" in note.body:
            return []

        related = find_related(note, self.vault_path)
        strong = [r.note.title for r in related if r.strength == "strong"][:max_links]
        if not strong:
            return []

        links_block = "\n## Liên quan\n" + "\n".join(f"- [[{t}]]" for t in strong) + "\n"
        with open(note_path, "a", encoding="utf-8") as f:
            f.write(links_block)
        return strong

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

    def build_graph(self, folder: str | None = None, links_only: bool = False) -> dict:
        """Build knowledge graph trong Neo4j từ vault.

        Hai chế độ:
        - links_only=True  → CHỈ dựng graph wikilink kiểu Obsidian (0 LLM, tức thì):
          Note nodes + cạnh LINKS_TO từ [[wikilink]]. Rẻ, dùng thường xuyên.
        - links_only=False → đầy đủ: + chunk + semantic triple (LLM, tốn). Dùng khi
          cần hỏi-đáp đa-hop sâu.

        Wikilink LINKS_TO luôn được dựng ở cả 2 chế độ (vì free).

        Args:
            folder: Sub-folder giới hạn phạm vi (vd "00_Inbox"); None = cả vault.
            links_only: True để bỏ qua trích triple LLM.
        """
        from . import vault_io
        from .config import get_settings
        from .graph import (
            detect_insert_conflicts,
            ensure_constraints,
            prune_orphan_notes,
            upsert_chunk,
            upsert_links,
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
        total_links = 0
        new_entities: list[str] = []
        errors = []

        for note in notes:
            upsert_note(session, note)
            # Phase 20: cạnh wikilink LINKS_TO — luôn dựng (0 LLM)
            try:
                total_links += upsert_links(session, note)
            except Exception as e:
                errors.append(f"{note.title} [links]: {e}")

            if links_only:
                continue

            # Chunk nodes (Phase 9A — NodeRAG granularity)
            try:
                for chunk in vault_io.extract_chunks(note):
                    upsert_chunk(session, chunk)
                    total_chunks += 1
            except Exception as e:
                errors.append(f"{note.title} [chunks]: {e}")
            # Semantic triples — LLM (Phase 18: valid_from = note created date)
            try:
                from .extract import extract_triples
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
        if not links_only and settings.conflict_detect_on_insert and new_entities:
            try:
                conflicts = detect_insert_conflicts(session, new_entities)
            except Exception as e:
                logger.warning(f"conflict detection failed: {e}")

        # Prune orphan nodes if full vault rebuild
        pruned = 0
        if not folder:
            pruned = prune_orphan_notes(session, {n.title for n in notes})

        logger.info(
            f"build_graph({'links' if links_only else 'full'}): "
            f"{len(notes)} notes, {total_links} links, {total_chunks} chunks,"
            f" {total_triples} triples"
        )
        return {
            "status": "done",
            "mode": "links_only" if links_only else "full",
            "notes": len(notes),
            "links": total_links,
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

        try:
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
        finally:
            self.close()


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
