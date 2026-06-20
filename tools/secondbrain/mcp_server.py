"""MCP Server Bridge (pivot LLM-Wiki, Phase 21).

JSON-RPC over stdio. Tools exposed:
- read_brain(query)            → semantic+keyword search toàn vault (0 Neo4j)
- reflect_to_brain(content)    → ghi/cập nhật note (file I/O thuần)
- save_learning(q, a, tags?)   → Q&A → Learning Note + auto-link [[wikilink]]
- list_notes(folder)           → liệt kê note
- wiki_ingest(source, title?)  → nguồn raw → trang wiki (LLM tổng hợp) + index + log
- wiki_query(question)         → index-first hybrid search trên _Wiki
- wiki_lint()                  → health-check wiki (orphan/broken/stale)
- capture_from_url(url)        → fetch web → note 00_Inbox (raw)
"""

from __future__ import annotations

import json
import logging
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

logger = logging.getLogger("secondbrain.mcp_server")


@dataclass
class MCPRequest:
    method: str = ""
    jsonrpc: str = "2.0"
    params: dict[str, Any] = field(default_factory=dict)
    id: int | str | None = None         # None = notification (JSON-RPC không trả response)


@dataclass
class MCPResponse:
    jsonrpc: str = "2.0"
    result: Any = None
    error: dict | None = None
    id: int | str | None = None

    def to_json(self) -> str:
        return json.dumps({
            "jsonrpc": self.jsonrpc,
            "result": self.result,
            "error": self.error,
            "id": self.id,
        })


_TOOLS = [
    {
        "name": "read_brain",
        "description": "Search vault (semantic + keyword) — tra bộ não TRƯỚC khi search web.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Search query"}},
            "required": ["query"],
        },
    },
    {
        "name": "reflect_to_brain",
        "description": "Write/update note to Obsidian vault (file I/O, 0 LLM).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "Markdown with YAML frontmatter"},
                "note_path": {"type": "string", "description": "Path (default: 00_Inbox/)"},
            },
            "required": ["content"],
        },
    },
    {
        "name": "save_learning",
        "description": (
            "Lưu Q&A thành trang note trong _Wiki/ (LLM-owned) + tự gắn [[wikilink]]. "
            "Gọi sau khi trả lời câu hỏi technical để kiến thức không bị mất."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "answer": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "title": {"type": "string"},
            },
            "required": ["question", "answer"],
        },
    },
    {
        "name": "list_notes",
        "description": "List notes in folder.",
        "inputSchema": {
            "type": "object",
            "properties": {"folder": {"type": "string"}},
            "required": ["folder"],
        },
    },
    {
        "name": "wiki_ingest",
        "description": (
            "Tích hợp 1 nguồn raw vào lớp wiki (_Wiki/): LLM tổng hợp → trang concept "
            "+ cập nhật index.md + log.md. KHÔNG sửa nguồn raw."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "source": {"type": "string", "description": "Đường dẫn note raw"},
                "title": {"type": "string", "description": "Tên trang wiki đích (tùy chọn)"},
            },
            "required": ["source"],
        },
    },
    {
        "name": "wiki_query",
        "description": "Index-first hybrid search trên _Wiki → trang liên quan để tổng hợp.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string"},
                "k": {"type": "integer", "default": 5},
            },
            "required": ["question"],
        },
    },
    {
        "name": "wiki_save",
        "description": (
            "Query → file back: lưu câu trả lời/phân tích giá trị thành trang wiki mới "
            "(_Wiki/) để kiến thức tích lũy thay vì trôi vào chat."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "body": {"type": "string", "description": "Body markdown"},
                "sources": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "body"],
        },
    },
    {
        "name": "wiki_lint",
        "description": "Health-check wiki: orphan / broken link / stale / thiếu frontmatter.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "capture_from_url",
        "description": "Fetch web page → strip HTML → note 00_Inbox/ (nguồn raw).",
        "inputSchema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
]


class MCPServer:
    """MCP Server — LLM-Wiki bridge (markdown-first, 0 Neo4j)."""

    def __init__(self, vault_path: Path = None):
        self.vault_path = vault_path or Path(__file__).parent.parent.parent / "vault"
        logger.info(f"MCP Server initialized. Vault: {self.vault_path}")

    def close(self):
        """Không còn tài nguyên dài hạn (Neo4j đã gỡ) — giữ cho tương thích."""

    def handle_request(self, request: MCPRequest) -> MCPResponse:
        try:
            method = request.method
            params = request.params or {}

            if method == "initialize":
                return MCPResponse(
                    result={
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "secondbrain", "version": "2.0.0"},
                    },
                    id=request.id,
                )
            if method == "initialized":
                return MCPResponse(result={}, id=request.id)
            if method == "tools/list":
                return MCPResponse(result={"tools": _TOOLS}, id=request.id)

            if method == "tools/call":
                tool_name = params.get("name")
                args = params.get("arguments", {})
                result = self._dispatch(tool_name, args)
                if result is None:
                    return MCPResponse(
                        error={"code": -32601, "message": f"Tool not found: {tool_name}"},
                        id=request.id,
                    )
                return MCPResponse(
                    result={"content": [
                        {"type": "text", "text": json.dumps(result, ensure_ascii=False)}
                    ]},
                    id=request.id,
                )

            # Legacy direct method dispatch
            result = self._dispatch(method, params)
            if result is None:
                return MCPResponse(
                    error={"code": -32601, "message": f"Method not found: {method}"},
                    id=request.id,
                )
            return MCPResponse(result=result, id=request.id)

        except Exception as e:
            logger.exception(f"Error handling request: {request.method}")
            return MCPResponse(error={"code": -32603, "message": str(e)}, id=request.id)

    def _dispatch(self, name: str, args: dict) -> Any:
        """Trả về kết quả dict, hoặc None nếu tool không tồn tại."""
        if name == "read_brain":
            return self.read_brain(args.get("query"))
        if name == "reflect_to_brain":
            return self.reflect_to_brain(args.get("content"), args.get("note_path"))
        if name == "save_learning":
            return self.save_learning(
                question=args.get("question", ""),
                answer=args.get("answer", ""),
                tags=args.get("tags"),
                title=args.get("title"),
            )
        if name == "list_notes":
            return self.list_notes(args.get("folder", "00_Inbox"))
        if name == "wiki_ingest":
            return self.wiki_ingest(args.get("source"), args.get("title"))
        if name == "wiki_query":
            return self.wiki_query(args.get("question"), args.get("k", 5))
        if name == "wiki_save":
            return self.wiki_save(args.get("title"), args.get("body"), args.get("sources"))
        if name == "wiki_lint":
            return self.wiki_lint()
        if name == "capture_from_url":
            return self.capture_from_url(args.get("url"))
        return None

    # ── search / write ────────────────────────────────────────────────────────
    def read_brain(self, query: str, depth: int = 1) -> dict:
        """Tra bộ não: query WIKI trước (index-first, hybrid, đã cache). Fallback note raw.

        Tiêm 'Hồ sơ chủ nhân' (_Persona.md) lên đầu → câu trả lời mang chất 'AI của [Tên]'.
        """
        from . import wiki

        context, entities = [], []
        top_k = max(depth + 2, 3)
        persona = wiki.load_persona(self.vault_path)
        if persona:
            context.append(f"# Hồ sơ chủ nhân (persona)\n\n{persona}")
        try:
            res = wiki.query_context(self.vault_path, query, k=top_k, full_body=True)
            for p in res.get("pages", []):
                context.append(f"# {p['title']}\n\n{p.get('body') or p.get('snippet', '')}")
                entities.append(p["title"])
            if not entities:                      # wiki chưa có trang liên quan → quét note raw
                ctx, entities = self._raw_keyword_search(query, top_k)
                context.extend(ctx)
        except Exception as e:
            logger.warning(f"read_brain error: {e}")
            context.append(f"Error searching brain: {e}")
        return {
            "context": context,
            "entities": list(dict.fromkeys(entities)),
            "graph_paths": [],
            "found": len(entities) > 0 or bool(persona),
        }

    def _raw_keyword_search(self, query: str, top_k: int) -> tuple[list[str], list[str]]:
        """Fallback 0-embedding: quét nguồn raw (ngoài _Wiki) bằng keyword overlap."""
        from . import wiki

        q_terms = {t for t in query.lower().split() if len(t) > 2}
        scored = []
        for n in wiki.all_notes_outside_wiki(self.vault_path):
            overlap = sum(1 for t in q_terms if t in f"{n.title} {n.body}".lower())
            if overlap:
                scored.append((n, overlap / max(len(q_terms), 1)))
        scored.sort(key=lambda x: x[1], reverse=True)
        top = scored[:top_k]
        return ([f"# {n.title}\n\n{n.body[:600].strip()}" for n, _ in top],
                [n.title for n, _ in top])

    def reflect_to_brain(self, content: str, note_path: str | None = None) -> dict:
        """Write/update note in Obsidian vault. Zero LLM calls."""
        import urllib.parse
        from datetime import datetime

        if note_path is None:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
            note_path = self.vault_path / "00_Inbox" / f"auto_{timestamp}.md"
        else:
            note_path = self.vault_path / note_path
        # Guardrail: chặn path-traversal — KHÔNG cho ghi ra ngoài vault (../../etc...).
        base = self.vault_path.resolve()
        if base != note_path.resolve() and base not in note_path.resolve().parents:
            return {"status": "rejected", "reason": "path ngoài vault", "path": str(note_path)}
        note_path.parent.mkdir(parents=True, exist_ok=True)
        status = "created" if not note_path.exists() else "updated"
        note_path.write_text(content, encoding="utf-8")
        rel = str(note_path.relative_to(self.vault_path)).replace("\\", "/")
        obsidian_uri = (
            f"obsidian://open?vault={urllib.parse.quote(self.vault_path.name)}"
            f"&file={urllib.parse.quote(rel)}"
        )
        logger.info(f"Reflected to brain: {rel}")
        return {"path": rel, "status": status, "obsidian_uri": obsidian_uri}

    def save_learning(
        self, question: str, answer: str,
        tags: list[str] | None = None, title: str | None = None,
    ) -> dict:
        """Q&A → trang note trong _Wiki/ (LLM-owned) + auto-link [[wikilink]].

        Trước đây ghi vào 00_Inbox (lớp raw của user) → vi phạm guardrail 'LLM chỉ ghi _Wiki'.
        Nay đi qua wiki.write_page: title được sanitize, index rebuild, log ghi nhận.
        """
        from . import wiki

        if not title:
            first_line = question.strip().splitlines()[0][:80] if question.strip() else ""
            title = first_line or "Learning Note"
        resolved_tags = list(tags) if tags else []
        if "type/learning" not in resolved_tags:
            resolved_tags = ["type/learning", *resolved_tags]
        body = "\n".join([
            f"# {title}", "", "## Câu hỏi", "", question.strip(), "",
            "## Kiến thức", "", answer.strip(),
        ])
        res = wiki.write_page(
            self.vault_path, title, body, page_type="note", tags=resolved_tags
        )
        wiki.log_event(
            self.vault_path, "save", res["title"], f"→ [[{res['title']}]] ({res['action']})"
        )
        res["path"] = str(Path(res["page"]).relative_to(self.vault_path)).replace("\\", "/")
        try:
            res["linked_to"] = self._inject_related_links(Path(res["page"]))
        except Exception as e:
            logger.debug(f"auto-link skipped: {e}")
        return res

    def _inject_related_links(self, note_path: Path, max_links: int = 5) -> list[str]:
        """Thêm mục '## Liên quan' với [[wikilink]] tới note 'strong' (cosine, 0 LLM)."""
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

    def list_notes(self, folder: str = "00_Inbox") -> dict:
        try:
            from . import vault_io

            folder_path = self.vault_path / folder
            if not folder_path.is_dir():
                return {"folder": folder, "notes": []}
            notes = [
                {
                    "name": note.title,
                    "path": str(note.path.relative_to(self.vault_path)),
                    "tags": note.tags,
                    "status": note.meta.get("status"),
                }
                for note in vault_io.iter_notes(folder_path)
            ]
            return {"folder": folder, "notes": notes}
        except Exception as e:
            logger.warning(f"list_notes error: {e}")
            return {"folder": folder, "notes": []}

    # ── wiki ────────────────────────────────────────────────────────────────────
    def wiki_ingest(self, source: str, title: str | None = None) -> dict:
        from . import wiki
        from .config import get_settings

        if not source:
            return {"error": "source required"}
        # Dưới Antigravity, LLM do IDE quản lý → wiki_ingest (gọi litellm) KHÔNG tự tổng hợp được.
        # Giao việc lại: trả nguyên nội dung nguồn + hướng dẫn để agent tự tổng hợp rồi wiki_save.
        if get_settings().llm_model == "antigravity":
            from .vault_io import load_note

            src_path = Path(source) if Path(source).is_absolute() else self.vault_path / source
            content = ""
            try:
                content = load_note(src_path).body
            except Exception as e:  # noqa: BLE001
                logger.warning(f"wiki_ingest đọc nguồn lỗi: {e}")
            existing = [p.title for p in wiki.iter_wiki_pages(self.vault_path)]
            return {
                "action": "delegate_to_agent",
                "message": (
                    "Antigravity quản lý LLM nên wiki_ingest không tự gọi được. HÃY tự PHÂN RÃ "
                    "nguồn dưới đây thành 1 HOẶC NHIỀU trang: 1 concept chính + trang RIÊNG cho "
                    "mỗi entity/khái niệm con; nối nhau bằng [[link]] (ưu tiên 2 chiều) và link "
                    "tới trang ĐÃ CÓ (xem existing_pages); diễn giải tiếng Việt giữ thuật ngữ Anh; "
                    "gắn cờ '> ⚠️ Mâu thuẫn:' nếu trái claim cũ. Lưu MỖI trang bằng "
                    "wiki_save(title, body), KHÔNG dùng reflect_to_brain (thiếu frontmatter)."
                ),
                "source": source,
                "source_content": content,
                "existing_pages": existing,
            }
        return wiki.ingest(self.vault_path, source, page_title=title or None)

    def wiki_query(self, question: str, k: int = 5) -> dict:
        from . import wiki

        return wiki.query_context(self.vault_path, question or "", k=k)

    def wiki_save(self, title: str, body: str, sources: list[str] | None = None) -> dict:
        from . import wiki

        if not title or not body:
            return {"error": "title + body required"}
        return wiki.save_page(self.vault_path, title, body, sources=sources)

    def wiki_lint(self) -> dict:
        from . import wiki

        rep = wiki.lint(self.vault_path)
        wiki.log_event(self.vault_path, "lint", f"{rep.total_pages} trang")
        return {
            "total_pages": rep.total_pages,
            "orphans": rep.orphans,
            "broken_links": rep.broken_links,
            "stale": rep.stale,
            "missing_frontmatter": rep.missing_frontmatter,
            "missing_xrefs": rep.missing_xrefs,
            "missing_pages": rep.missing_pages,
            "contradictions": rep.contradictions,
            "unreviewed_writeback": rep.unreviewed_writeback,
        }

    def capture_from_url(self, url: str) -> dict:
        try:
            from .capture import capture_from_url as _capture

            result = _capture(url, self.vault_path, save=True)
            return {"title": result.title, "saved_path": result.saved_path, "status": "captured"}
        except Exception as e:
            logger.warning(f"capture_from_url error: {e}")
            return {"status": "failed", "reason": str(e)}

    # ── stdio loop ──────────────────────────────────────────────────────────────
    def _process_line(self, line: str) -> str | None:
        """Xử lý 1 dòng JSON-RPC → JSON response, hoặc None nếu là notification (không trả).

        Dựng request PHÒNG THỦ (không `**` unpack): client gửi `notifications/initialized`
        thiếu `id`/`params` — unpack sẽ TypeError làm sập server → client báo EOF ở tools/list.
        """
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            return MCPResponse(error={"code": -32700, "message": "Parse error"}, id=None).to_json()
        req = MCPRequest(
            jsonrpc=data.get("jsonrpc", "2.0"),
            method=data.get("method", ""),
            params=data.get("params") or {},
            id=data.get("id"),
        )
        if req.id is None:          # notification (vd notifications/initialized) → không trả
            return None
        return self.handle_request(req).to_json()

    def run(self):
        """Run MCP server loop (stdio JSON-RPC, UTF-8)."""
        stdin = open(sys.stdin.fileno(), encoding="utf-8", closefd=False)
        stdout = open(sys.stdout.fileno(), "w", encoding="utf-8", closefd=False)
        logger.info("MCP Server started. Listening on stdin (utf-8)...")
        try:
            for line in stdin:
                line = line.strip()
                if not line:
                    continue
                out = self._process_line(line)
                if out is not None:
                    stdout.write(out + "\n")
                    stdout.flush()
        finally:
            self.close()


def main():
    import os

    os.environ["ANTIGRAVITY_MCP_MODE"] = "true"
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s [%(name)s] %(levelname)s: %(message)s"
    )
    from .config import get_settings

    vault = get_settings().vault_path
    logger.info("=" * 60)
    logger.info("🧠 Second Brain MCP Server — LLM-Wiki")
    logger.info(f"Vault: {vault}")
    logger.info("=" * 60)
    MCPServer(vault).run()


if __name__ == "__main__":
    main()
