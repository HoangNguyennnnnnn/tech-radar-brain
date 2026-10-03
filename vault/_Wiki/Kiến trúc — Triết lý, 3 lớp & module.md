---
type: guide
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
updated: '2026-10-03'
---

# Kiến trúc — Triết lý, 3 lớp & module

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]].

## 1. Triết lý: LLM-Wiki thay vì RAG
| | RAG | [[Large Language Model|LLM]]-Wiki (project này) |
|---|---|---|
| Khi hỏi | Lục lại [[Raw sources|tài liệu thô]] **mỗi lần** | Đọc trang **đã biên dịch** |
| Token | Cao (đọc lại) | Thấp (biên dịch 1 lần) |
| Kiến thức | Không tích luỹ | **Tích luỹ** (compounding) |
| Ảo giác | Dễ | Ít (trang gọn, có cross-ref) |

Ẩn dụ: **LLM = compiler**, nguồn thô = *source code*, wiki = *binary đã biên dịch*.

## 2. Ba lớp dữ liệu
| Lớp | Vị trí | Ai sửa | Git |
|---|---|---|---|
| **Nguồn thô** (bất biến) | `00_Inbox/` | Người curate; **AI chỉ đọc** | gitignored |
| **Wiki** (tích luỹ) | `_Wiki/` | **AI sở hữu hoàn toàn** | tracked |
| **Schema/meta** | `_Wiki/_meta/` | Người + AI | một phần tracked |

`_meta/` chứa: `index.md` (catalog), `log.md` (lịch sử append-only), `_SCHEMA.md` (hợp đồng),
`.ingest_ledger.json` (chống [[Tool — Ingest & WiCER|ingest]] lại), `.embcache.json` (cache vector).

## 3. Bản đồ module (`tools/secondbrain/`, import là `secondbrain`)
| File | Vai trò |
|---|---|
| `config.py` | Pydantic settings, prefix `SB_` (model LLM, model embedding, vault path) |
| `vault_io.py` | `Note(path, meta, body)`, thuộc tính `.title`/`.wikilinks`, `load_note`/`save_note`/`iter_notes` |
| `llm.py` | `llm.complete()` — **mọi** lần gọi LLM đi qua đây (litellm) |
| `embeddings.py` | `embed()`, `embed_cached()` (cache theo hash+model), `cosine()` |
| `linking.py` | `find_related()` auto-link [[Cosine similarity|cosine]] (cache riêng `.linkcache.json`) |
| `capture.py` | Nạp nguồn → `00_Inbox` (xem [[Tool — Capture (nạp nguồn)]]) |
| `office.py` | Trích text Office/PDF (xem [[Tool — Capture (nạp nguồn)]]) |
| `wiki.py` ★ | Lõi: ingest/query/lint/dream/memory-evolution |
| `cli.py` | Giao diện `sb ...` (Typer/Rich) |
| `mcp_server.py` | Cầu nối [[AI Agent]] — 13 MCP tools (xem [[Kiến trúc — Hai chế độ chạy]]) |

> Quy ước code: dep nặng **import lười** (trong hàm) để base nhẹ; mọi LLM qua `llm.complete()`;
> embedding qua `embeddings.embed()`; đọc note qua `vault_io`. Pipeline idempotent.

Tiếp: [[Kiến trúc — Luồng dữ liệu end-to-end]].