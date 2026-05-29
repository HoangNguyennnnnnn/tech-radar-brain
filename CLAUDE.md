# CLAUDE.md — Second Brain (Theme 02)

> File hướng dẫn cho AI agent (Claude Code). **Đọc trước khi code.** Quy ước ngôn ngữ:
> diễn giải bằng tiếng Việt, thuật ngữ kỹ thuật + định danh code giữ tiếng Anh.

## 1. Dự án là gì

Xây "bộ não thứ hai" gồm 3 lớp chồng lên nhau:

1. **Vault** — kho note Obsidian (markdown + YAML), tổ chức theo PARA.
2. **Lớp AI tự tổ chức (MVP)** — auto-tag, auto-link, weekly digest.
3. **Lớp PKG / GraphRAG** — trích semantic triples → Neo4j → hỏi-đáp đa-hop, truy vết nguồn.

**Nguyên tắc cốt lõi (bất biến):**
- **Thiết kế ngược từ truy xuất** — trước khi tạo/định dạng note, hỏi *"tôi sẽ tìm lại nó bằng cách nào?"* (text search / tag / link / folder). Cấu trúc note phục vụ cách truy xuất.
- **Inbox-first** — capture nhanh vào `00_Inbox/`, xử lý/chuẩn hoá theo batch cuối ngày. Không ép format lúc ghi.
- **Local-first & privacy** — embedding chạy local; note nhạy cảm KHÔNG đẩy lên cloud LLM (tách vault riêng / Encrypt).

**Quyết định kiến trúc đã chốt (không tự đổi nếu chưa hỏi người dùng):**
MVP (Phase 0-1) ✅ • PKG/GraphRAG (Phase 2-5) ✅ • **MCP Server Bridge (Phase 6-8) ✅** — LLM qua Antigravity 2.0 thông qua MCP protocol (không quản lý API key), Neo4j local (Docker), Fallback chain (Antigravity → Ollama).

**Trạng thái hiện tại (2026-05-29):** Phase 0–20 hoàn thành (Phase 19 save_learning + multi-IDE; Phase 20 wikilink graph 0-LLM kiểu Obsidian). 209 unit test xanh.

**Tính năng hiện có (tóm tắt nhanh):**

| Nhóm | Làm được gì | Lệnh / Tool |
|---|---|---|
| **Capture** | Lưu note, web page, git commit, RSS, transcript họp | `sb capture url/commit/rss/meeting` · MCP `capture_from_url` |
| **Tổ chức** | Auto-tag, auto-link (cosine), weekly digest | `sb tag` · `sb link` · `sb digest` |
| **Knowledge Graph** | Trích triple → Neo4j, community Leiden, Canvas visualize | `sb graph build/communities/canvas` |
| **Wikilink Graph (0 LLM)** | AI tự gắn `[[link]]` khi lưu → graph kiểu Obsidian, miễn phí | `sb graph links` · MCP `build_graph(links_only)` |
| **Hỏi-đáp** | GraphRAG (local+global+multi-hop), adaptive PageRank | `sb ask` · MCP `read_brain` |
| **Lưu hội thoại** | Sau khi giải thích concept → hỏi lưu → tạo Learning Note | MCP `save_learning` |
| **Memory** | Ebbinghaus decay, reinforce on access, conflict detect | `sb decay` |
| **Ôn tập** | Spaced repetition (FSRS), nhắc note quá hạn | `sb review` · Obsidian Spaced Repetition |
| **Persona** | Build profile từ vault, inject vào mọi LLM query | `sb persona build/show` |
| **Freshness** | Triples có valid_from, boost mới/phạt cũ, flag stale | tự động trong `ask` |
| **Đo lường** | 5 chỉ số cấu trúc + LLM-as-judge semantic | `sb measure [--semantic]` |
| **Benchmark** | A/B QA pairs + faithfulness judge | `sb benchmark generate/run/report` |

## 2. Tech stack

| Lớp | Lựa chọn |
|---|---|
| Phase 9 | **NodeRAG** heterogeneous graph (Chunk/Relation/Attribute nodes) + **Canvas** auto-gen + query cache |
| Phase 10 | **FSRS** spaced rep + **ArchRAG** attributed community + **HyperGraphRAG** n-ary hyperedge |
| Phase 11 | **Adaptive query routing** (Deep GraphRAG) + **Contradiction Resolution Agent** + **Knowledge Gap Detection** |
| Phase 12 | **Noise Gate** (MemORAI dual-layer) — filter boilerplate/noise trước khi index Neo4j |
| Phase 13 | **Persona Synthesis** — PersonaProfile từ vault, inject vào mọi LLM query |
| Phase 14 | **Dynamic Weighted PageRank** — networkx subgraph + personalization từ seed scores |
| Phase 15 | **Real Benchmark** — QA pairs + LLM-as-judge, A/B comparison (noise/persona impact) |
| Phase 16 | **Dynamic Memory Decay** (FadeMem) — Ebbinghaus decay + reinforce + real-time conflict detect |
| Phase 17 | **Passive Capture** (Second Me) — URL/commit/RSS/meeting → 00_Inbox (stdlib, no heavy deps) |
| Phase 18 | **Temporal Freshness** — valid_from triples + freshness boost + stale triple detection |
| Tooling | Python 3.11+, quản lý bằng **uv** |
| CLI | **Typer** + **Rich** (lệnh `sb`) |
| Đọc note | **python-frontmatter** + **markdown-it-py** |
| **AI Brain (Phase 6+)** | **Antigravity 2.0** (IDE AI) thông qua **MCP Protocol** (JSON-RPC stdio) |
| LLM gateway | **litellm** (`SB_LLM_MODEL` — fallback Ollama nếu Antigravity unavailable) |
| Embedding | **fastembed** (local, ONNX) + **Matryoshka** support (variable dim 256-768) |
| Triple extraction | **LLM custom JSON** + **Causal extraction** (Problem→Cause→Solution) |
| Graph DB | **Neo4j 5** (docker-compose) + **Hyper-RAG** (multi-entity relations) |
| Community detection | **Neo4j GDS** Leiden (hierarchical clustering) |
| Search | **Hybrid** (BM25 keyword + Vector semantic + Graph relational) |
| Memory decay | **FadeMem-style** (Phase 16): Ebbinghaus decay `memory_strength` + reinforce on access; SimpleMem summaries làm fallback |
| Test / lint | **pytest**, **ruff** |
| Obsidian | Smart Connections, Dataview, Templater, Calendar, Obsidian Git, Spaced Repetition |

## 3. Cấu trúc repo

```
CLAUDE.md  README.md  Plan.md           # Plan.md = tài liệu SOTA gốc, không sửa
.env.example  pyproject.toml  docker-compose.yml
antigravity.config.js                   # MCP server config cho Antigravity IDE
vault/                 # Bộ não thứ hai (Obsidian) — TRỐNG, sẵn sàng dùng thật
  00_Inbox/ 01_Projects/ 02_Areas/ 03_Resources/ 04_Archives/
  _Atomic/             # evergreen / single-concept notes
  _Templates/          # 5 template: Daily, Meeting, Learning, Research, System_Design
  _Meta/               # Dashboard Dataview + MOC + Insight/Narrative/Decisions weekly
  .obsidian/           # plugins + graph.json (filter _Templates/_Meta)
tools/secondbrain/     # Python package (import là `secondbrain`)
  config.py vault_io.py llm.py embeddings.py cli.py
  tagging.py linking.py digest.py          # Phase 2
  extract.py graph.py community.py query.py # Phase 3
  measure.py                                # Phase 4
  review.py insight.py                      # Phase 5 (spaced rep + contradictions + insight)
  mcp_server.py causal_extractor.py         # Phase 6 (MCP bridge, causal RAG)
  insight_agent.py                          # Phase 8 (autonomous insights)
  canvas.py                                 # Phase 9B (Obsidian Canvas từ community)
  noise_filter.py persona.py benchmark.py   # Phase 12/13/15 (noise gate, persona, benchmark)
  decay.py capture.py                       # Phase 16/17 (memory decay, passive capture)
tools/prompts/         # prompt templates (tag_eval, qa_*, memory_gate, persona_*, hyperedge_extract, ...)
tests/                 # 205 unit test xanh (22 file)
scripts/measure.py post-commit.sh          # Phase 4 wrapper + Phase 17 git hook
docs/                  # workflow-diagram, plugin-setup, measurement-report, SECURITY_POLICY, OUTDATED_INFO_POLICY, benchmark-report
```

> Package nằm ở `tools/secondbrain/` nhưng import là `secondbrain` (cấu hình ở `[tool.hatch.build.targets.wheel] packages`).

## 4. Lệnh hay dùng

```bash
# Setup đầy đủ (một lần):
uv sync --extra ai --extra graph     # cài toàn bộ deps
cp .env.example .env                 # SB_LLM_MODEL=antigravity, SB_LLM_FALLBACK=ollama/mistral

# Neo4j (cần chạy thường trực)
docker compose up -d neo4j           # http://localhost:7474 (neo4j/secondbrain)

# MCP Server (Antigravity tự start qua antigravity.config.js)
python -m secondbrain.mcp_server     # hoặc để Antigravity tự gọi

# MCP Tools (gọi qua Antigravity):
#   read_brain(query)                → search vault + graph (Phase 16: reinforce note)
#   reflect_to_brain(content, path) → lưu note vào vault (0 LLM cost)
#   search_graph(entity)            → 1-hop graph search
#   list_notes(folder)              → liệt kê note
#   get_contradiction_pairs()       → xem mâu thuẫn
#   build_graph(folder?)            → extract triples + upsert Neo4j (+ conflict detect)
#   generate_canvas(community_id?)  → Obsidian Canvas từ community
#   filter_note(note_path)          → noise gate cho 1 note
#   get_persona_context()           → persona system prompt
#   rebuild_persona(owner_name?)    → build lại Persona Profile
#   capture_from_url(url)           → fetch web → noise gate → note (Phase 17)

# CLI — chạy trực tiếp khi cần
uv run sb validate                   # kiểm tra YAML mọi note
uv run sb tag --inbox                # gợi ý tag cho note inbox
uv run sb link <note>                # tìm note liên quan (cosine)
uv run sb digest                     # tóm tắt inbox → Weekly Digest
uv run sb graph build --all          # build graph toàn bộ (dùng LLM)
uv run sb graph communities          # phân cụm + tóm tắt community
uv run sb ask "..."                  # GraphRAG query
uv run sb measure                    # đo cấu trúc (rẻ, không LLM)
uv run sb measure --semantic         # + LLM-as-judge (tốn token)
uv run sb review [--apply]           # spaced repetition
uv run sb contradictions [--detect]  # liệt kê / dò mâu thuẫn
uv run sb insight [--save]           # narrative tuần → _Meta/

# Phase 9B: Canvas visualization
uv run sb graph canvas                   # tất cả communities → vault/_Meta/Maps/*.canvas
uv run sb graph canvas --community 0    # chỉ community 0

# Phase 12: Noise filter
uv run sb filter                         # dry-run: in tỷ lệ kept/dropped
uv run sb filter --apply                 # ghi noise_summary vào frontmatter
SB_NOISE_FILTER_ENABLED=true uv run sb graph build --all  # build với noise gate

# Phase 13: Persona synthesis
uv run sb persona build --save           # tạo _Meta/Persona_Profile.md
uv run sb persona show                   # đọc profile hiện tại
uv run sb persona system-prompt          # in system prompt inject vào query

# Phase 15: Benchmark
uv run sb benchmark generate            # sinh Q&A pairs → docs/benchmark_qa.jsonl
uv run sb benchmark run                 # chạy evaluation (cần Neo4j)
uv run sb benchmark run --no-persona    # A/B: không dùng persona
uv run sb benchmark report              # in docs/benchmark-report.md

# Phase 16: Dynamic memory decay
uv run sb decay                          # dry-run: đề xuất archive/prune theo strength
uv run sb decay --apply                  # ghi memory_strength + memory_layer

# Phase 17: Passive capture (00_Inbox/)
uv run sb capture url <url>              # fetch web → noise gate → note
uv run sb capture commit "<msg>"        # commit message → Decision note
uv run sb capture rss <feed-url>...      # RSS/Atom → note mỗi item
uv run sb capture meeting <transcript>   # transcript file → causal extract → Meeting note
# Git hook: cp scripts/post-commit.sh .git/hooks/post-commit && chmod +x ...

# Chất lượng — luôn chạy trước khi báo "done"
uv run pytest && uv run ruff check .
```

## 5. Quy ước

**YAML frontmatter — bắt buộc cho mọi note** (`vault_io.validate_frontmatter` kiểm tra):
```yaml
---
created: 2026-05-28          # bắt buộc
tags: [domain/ai-orchestration, type/learning]   # bắt buộc; namespace: project/ area/ domain/ type/
status: draft                # bắt buộc: draft | review | evergreen
confidence: medium           # bắt buộc: low | medium | high
related: ["[[Agent_Design]]"]  # tùy chọn
last_reviewed: 2026-05-28     # tùy chọn — phục vụ Spaced Repetition chống lỗi thời
importance: medium           # tùy chọn (Phase 9A): low | medium | high | critical
fsrs_stability: 1.0          # tùy chọn (Phase 10A): FSRS stability parameter
fsrs_difficulty: 0.5         # tùy chọn (Phase 10A): FSRS difficulty (0.1–1.0)
noise_summary: "..."         # tùy chọn (Phase 12): auto-generated bởi sb filter --apply
memory_strength: 0.85        # tùy chọn (Phase 16): auto bởi sb decay / reinforce
memory_layer: long_term      # tùy chọn (Phase 16): long_term | short_term
last_accessed: 2026-05-28    # tùy chọn (Phase 16): auto khi read_brain hit note
access_count: 12             # tùy chọn (Phase 16): số lần truy cập
source: https://...          # tùy chọn (Phase 17): nguồn capture (URL/git/rss/transcript)
---
```

- **Naming:** daily `YYYY-MM-DD_Topic_Context.md`; atomic dùng tên sạch `Ten_Khai_Niem.md` trong `_Atomic/` + tag `type/concept` (KHÔNG thêm tiền tố `[CONCEPT]` vì làm `[[wikilink]]` rối).
- **PARA:** `01_Projects` (việc có deadline) · `02_Areas` (trách nhiệm dài hạn) · `03_Resources` (tham khảo) · `04_Archives` (đã xong) · `_Atomic` (1 note = 1 khái niệm, evergreen).
- **Code style:**
  - Mọi lời gọi LLM qua `llm.complete()`; mọi embedding qua `embeddings.embed()`. KHÔNG gọi SDK rải rác.
  - Đọc/parse note qua `vault_io`. KHÔNG tự parse frontmatter chỗ khác.
  - Import dep nặng (litellm, fastembed, neo4j, langchain) **lười** (trong hàm) để base install gọn.
  - Type hints đầy đủ; pass `ruff check`. Prompt để trong `tools/prompts/`, không hard-code trong logic.
  - Pipeline phải **idempotent** — chạy lại không nhân đôi dữ liệu (graph upsert theo key, không insert mù).
- **Commit:** tiền tố `feat/fix/docs/test/chore:`, mô tả tập trung "tại sao".

## 6. Lộ trình Phase 0–4 (task con)

Trạng thái: **Phase 0–18 ✅**. 205 unit test xanh.

### Phase 0 — Scaffold & nền tảng ✅
- [x] `pyproject.toml` (uv) + cấu hình ruff/pytest
- [x] `config.py`, `llm.py` (litellm), `embeddings.py` (fastembed)
- [x] `cli.py` (Typer, mọi lệnh; Phase 2+ stub)
- [x] `.env.example`, `docker-compose.yml`, `README.md`, `docs/` stubs
- [x] Smoke test: `uv run sb --help`, `uv run pytest` xanh

### Phase 1 — Vault Foundation ✅
- [x] Cây thư mục PARA + `_Atomic`/`_Templates`/`_Meta`
- [x] 5 template Templater: `Daily_Note`, `Meeting_Note`, `Learning_Note`, `Research_Note`, `System_Design_Note`
- [x] `.obsidian/community-plugins.json` + `docs/plugin-setup.md`
- [x] `graph.json` filter `-path:_Templates -path:_Meta` (không hiện system files trong Obsidian graph)
- [x] Dashboard Dataview trong `_Meta`
- [x] `vault_io.py` parse + `validate_frontmatter` (+ test) — `sb init`, `sb validate`
- [x] Vault hiện **trống** (note mẫu đã xoá 2026-05-28), sẵn sàng dùng thật

### Phase 2 — Vòng lặp AI tổ chức = MVP ✅  (`uv sync --extra ai`)
- [x] `tagging.py`: note → tag-set vault → LLM gợi ý 3–5 tag + lý do (prompt ở `prompts/`)
- [x] `linking.py`: embed vault (fastembed) → cosine > `SB_COSINE_THRESHOLD` → phân loại link mạnh (≥ strong) / yếu
- [x] `digest.py`: tóm tắt `00_Inbox/` → note "Weekly Digest"
- [x] Wire lệnh `sb tag|link|digest`; test 17/17 pass (mock LLM cho tag/digest, test thật cosine logic)
- [x] **Mốc MVP:** `sb link` chạy end-to-end trên vault thật, fastembed model load OK

### Phase 3 — PKG + GraphRAG ✅  (`--extra graph` + `docker compose up -d neo4j`)
- [x] `extract.py`: trích triple LLM với schema ràng buộc (5 node types, 4 rel types); `--dry-run` in triples
- [x] `graph.py`: upsert idempotent vào Neo4j (MERGE theo name/title); Note + entity + triple nodes
- [x] `community.py`: Leiden (GDS) phân cấp → mỗi cluster 1 summary (LLM); projection chỉ project rel types thực sự tồn tại
- [x] `query.py`: GraphRAG local (entity + 1-hop neighborhood) + global (community summaries), LLM answer kèm note nguồn
- [x] Wire `sb extract`, `sb graph build|communities`, `sb ask`; 48 unit test xanh (mock Neo4j + mock LLM)

### Phase 4 — Đo lường & tinh chỉnh ✅
- [x] `tools/secondbrain/measure.py` tính 5 chỉ số cấu trúc → `docs/measurement-report.md`
- [x] `scripts/measure.py` (wrapper); `sb measure` wired; unit test xanh
- [ ] Tinh chỉnh prompt + ngưỡng cosine theo kết quả đo thực tế (sau khi có dữ liệu thật)

### Phase 5 — Hardening + tính năng "second-brain" thực ✅
- [x] **A1 — Fix PKG Coverage**: intersection-based (≤100%); `graph.existing_note_titles` + `prune_orphan_notes`
- [x] **A2 — LLM fallback chain**: `SB_LLM_FALLBACK` (csv litellm ids) → `llm.complete()` tự chuyển khi 429/auth
- [x] **B — Semantic eval**: `sb measure --semantic` → `eval_tag_quality` + `eval_blind_qa`; 2 nhóm Cấu trúc/Ngữ nghĩa
- [x] **D1 — `sb review`**: spaced rep theo `confidence` (low 7d/medium 21d/high 60d); `--apply` cập nhật `last_reviewed`
- [x] **D2 — `sb contradictions`**: liệt kê CONTRADICTS; `--detect` dùng LLM dò mới
- [x] **D3 — `sb insight`**: narrative tuần; `--save` → `_Meta/Insight_YYYY-Www.md`
- [x] 94 unit test xanh

### Phase 6 — Antigravity MCP Server Bridge ✅
- [x] **MCP Server**: `mcp_server.py` — JSON-RPC 2.0 stdio; handles `initialize` / `tools/list` / `tools/call`
- [x] **6 tools**: `read_brain`, `reflect_to_brain` (0 LLM cost), `search_graph`, `list_notes`, `get_contradiction_pairs`, `build_graph`
- [x] **Antigravity Config**: `antigravity.config.js` — `python -m secondbrain.mcp_server` với `cwd` project root
- [x] **LLM routing**: `ANTIGRAVITY_MCP_MODE=true` env var → dùng Antigravity LLM; nếu không → Ollama fallback
- [x] **Graceful Fallback**: Neo4j offline → empty results; embedding missing → BM25 fallback
- [x] Tests: `test_mcp_server.py` (16 test, mock JSON-RPC calls, verify schema)

### Phase 7 — Deep Graph Reasoning (Hyper-RAG + Causal) ✅
- [x] **Causal Extraction**: `causal_extractor.py` — `(Problem)→[CAUSED_BY]→(Cause)→[SOLVED_BY]→(Solution)`; node types `RootCause`, `Decision`, `Trade-off`
- [x] **Hybrid Search**: `query.py` kết hợp BM25 + Vector (cosine) + Graph (1-hop); merge by score
- [x] Tests: `test_causal_extraction.py`, `test_hybrid_search.py`

### Phase 8 — Autonomous Insights & Weekly Narrative ✅
- [x] **Insight Agent**: `insight_agent.py` — detect new concepts, orphans, contradictions, overdue reviews → JSON report
- [x] **Weekly Narrative**: `insight.py` upgrade — narrative "Tuần này..."; auto-save `_Meta/Narrative_2026_W{week}.md`
- [x] **Decision Records**: `insight.py` `generate_decision_records()` + `save_decision_records()` → `_Meta/Decisions_YYYY_Www.md`
- [x] **Templates**: 5 Obsidian templates + docs/SECURITY_POLICY.md + docs/OUTDATED_INFO_POLICY.md
- [x] 132 unit test xanh (16 test file)

### Phase 9 — NodeRAG Foundation + Canvas + Quick Wins ✅
- [x] **9A-1 Chunk nodes**: `vault_io.extract_chunks()` + `graph.upsert_chunk()` — sub-note retrieval granularity
- [x] **9A-2 `importance` field**: YAML optional field `low|medium|high|critical`; validated in `validate_frontmatter`
- [x] **9A-3 Obsidian URI**: `reflect_to_brain()` trả về `obsidian_uri` để click mở note
- [x] **9A-4 Query cache**: `_Meta/query_history.jsonl`, TTL 24h, `ask(use_cache=True)`
- [x] **9B Canvas**: `canvas.py` + `sb graph canvas [--community id]` + MCP `generate_canvas`
- [x] **9C NodeRAG refactor**: `ALLOWED_NODE_TYPES` += Chunk/Relation/Attribute; `ENTITY_NODE_TYPES` (5) cho Triple.is_valid; `ensure_heterogeneous_constraints()`, `upsert_relation_node()`; `_local_search()` traverse Chunk nodes

### Phase 10 — HyperGraph + FSRS + ArchRAG ✅
- [x] **10A FSRS**: `review.py` — `fsrs_next_review()`, `update_fsrs_stability()`; backward compat với fixed intervals
- [x] **10B ArchRAG**: `community.py` — `build_gds_projection_attributed()` với node properties
- [x] **10C HyperGraph**: `extract.py` — `Hyperedge` dataclass + `extract_hyperedges()`; `graph.py` — `upsert_hyperedge()` + INVOLVES edges; `prompts/hyperedge_extract.txt`

### Phase 11 — Adaptive Query + Proactive Agents ✅
- [x] **11A Adaptive routing**: `query.py` — `classify_query()` → local/community/global/multi_hop; `_local_search_deep()` cho 2-hop; `ask(adaptive=True)`
- [x] **11B Contradiction Resolution**: `insight.py` — `resolve_contradiction()` + `resolve_all_contradictions()` → tạo Reconciliation Note trong `00_Inbox/`
- [x] **11C Knowledge Gap Detection**: `insight_agent.py` — `detect_knowledge_gaps()` từ query history + orphan entities; `InsightReport.knowledge_gaps` field

### Phase 12 — Selective Memory Gate (Noise Filter) ✅
- [x] `noise_filter.py`: `ChunkRelevance` enum + `ChunkFilterResult` + `FilterReport`; `classify_chunk()` (LLM) + `filter_note_chunks()` (dual-layer) + `filter_vault()`
- [x] Prompts: `memory_gate.txt` (phân loại chunk) + `noise_summary.txt` (tóm tắt dropped)
- [x] `extract.py`: noise gate trong `_run_llm()` khi `SB_NOISE_FILTER_ENABLED=true`
- [x] CLI: `sb filter [--apply] [--folder] [--report]`; MCP tool: `filter_note`
- [x] Config: `SB_NOISE_FILTER_ENABLED`, `SB_NOISE_THRESHOLD`, `SB_NOISE_KNOWLEDGE_REF`
- [x] 9 unit test xanh

### Phase 13 — Persona Synthesis Layer ✅
- [x] `persona.py`: `PersonaSignal` + `PersonaProfile` (with `to_system_prompt()`, `to_markdown()`)
- [x] `extract_persona_signals()` (skip draft), `synthesize_persona()`, `build_persona()`, `load_persona()` (cache file)
- [x] Prompts: `persona_extract.txt` + `persona_synthesize.txt`
- [x] `query.py`: `ask()` load persona → inject vào `_generate_answer()` với `persona_ctx`
- [x] CLI: `sb persona build|show|system-prompt`; MCP tools: `get_persona_context`, `rebuild_persona`
- [x] 10 unit test xanh

### Phase 14 — Dynamic Weighted PageRank ✅
- [x] `query.py`: `SearchResult` dataclass + `_cosine_sim()` + `_find_seed_nodes()` (BM25) + `_build_query_subgraph()` (edge weights) + `_dynamic_pagerank()` (networkx) + `_local_search_pagerank()`
- [x] `_local_search(use_pagerank=False)` flag; `ask()` đọc `SB_PAGERANK_ENABLED`
- [x] `pyproject.toml`: thêm `networkx>=3.0` vào extras "graph"
- [x] Config: `SB_PAGERANK_ENABLED`, `SB_SUBGRAPH_MAX_NODES`, `SB_EDGE_WEIGHT_THRESHOLD`
- [x] 11 unit test xanh

### Phase 15 — Real Benchmark & Evaluation ✅
- [x] `benchmark.py`: `BenchmarkQA`, `BenchmarkResult`, `BenchmarkReport`; `generate_qa_pairs()` + `run_benchmark()` (A/B) + `save_report()`
- [x] Prompts: `qa_generate_persona.txt` + `qa_judge_faithfulness.txt`
- [x] CLI: `sb benchmark generate|run|report`; A/B flags: `--no-persona`, `--no-filter`
- [x] Output: `docs/benchmark_qa.jsonl` (ground truth) + `docs/benchmark-report.md`
- [x] 8 unit test xanh

### Phase 16 — Dynamic Memory Decay (FadeMem-style) ✅
- [x] **16A `decay.py`**: `ebbinghaus_strength()` v(t)=v₀·exp(-λ·Δt^β) + `importance_score()` + `assign_layer()`; `run_decay()` (suggest-only, `--apply` ghi `memory_strength`/`memory_layer`); `reinforce()` bump khi read_brain hit
- [x] `vault_io.Note`: properties `memory_strength`, `memory_layer`, `access_count`; CLI `sb decay [--apply]`
- [x] **16B conflict detect**: `graph.find_similar_entities()` + `detect_insert_conflicts()` (embedding cosine ≥ threshold); wired vào `build_graph` khi `SB_CONFLICT_DETECT_ON_INSERT`
- [x] Config: `SB_DECAY_*`, `SB_CONFLICT_*`; 13 unit test xanh

### Phase 17 — Passive Capture (Second Me-style) ✅
- [x] `capture.py` (stdlib only): `capture_from_url()` (urllib + html.parser + noise gate), `capture_from_commit()`, `capture_from_rss()` (xml.etree), `capture_from_transcript()` (causal extract)
- [x] CLI: `sb capture url|commit|rss|meeting`; MCP tool `capture_from_url`; git hook `scripts/post-commit.sh`
- [x] Capture-first: luôn lưu `00_Inbox/`; chạy Noise Gate (Phase 12) trước khi save nếu enabled
- [x] 11 unit test xanh

### Phase 18 — Temporal Knowledge Freshness ✅
- [x] `graph.upsert_triple(valid_from=...)`: set `r.valid_from` + `r.updated_at` trên relationship
- [x] `query._freshness_weight()` (exponential half-life) → boost edge mới trong PageRank subgraph khi `SB_FRESHNESS_ENABLED`
- [x] `insight_agent.detect_stale_triples()` → flag triple `valid_from` cũ; `InsightReport.stale_triples`
- [x] Config: `SB_FRESHNESS_*`; 8 unit test xanh

### Phase 19 — Conversation Capture + Multi-IDE MCP ✅
- [x] `mcp_server.save_learning(question, answer, tags, title)` → tạo Learning Note chuẩn schema vào `00_Inbox/`
- [x] `.claude/settings.json`: kết nối Claude Code với `sb-mcp` (vault absolute path, không cần cwd)
- [x] `CLAUDE.md` mục 10: sau khi giải thích technical → **hỏi user** trước khi lưu → gọi `save_learning`
- [ ] Phase 19B: HTTP bridge (`sb serve --port 7280`) → capture từ web UI (Claude.ai, ChatGPT) + bookmarklet
- [ ] Phase 19C: Config snippet cho Cursor / Windsurf / VS Code / Zed / JetBrains

### Phase 20 — Wikilink Graph kiểu Obsidian (0 LLM) ✅
- [x] `graph.upsert_links()` → cạnh `(:Note)-[:LINKS_TO]->(:Note)` từ `[[wikilink]]`; stub node cho note chưa tồn tại; idempotent
- [x] `mcp_server.build_graph(links_only=True)` → dựng graph chỉ wikilink, bỏ qua trích triple LLM; wikilink luôn upsert ở cả 2 chế độ (free)
- [x] `mcp_server._inject_related_links()` → khi `save_learning`, tự thêm mục `## Liên quan` với `[[link]]` tới note match 'strong' (cosine embedding local, 0 LLM)
- [x] CLI `sb graph links [--all/--inbox]`; tool schema `build_graph.links_only`
- [x] 3 unit test (upsert_links ×2 + save_learning auto-link); verify e2e trên Neo4j thật

## 7. Schema PKG (Phase 3 + 9C)

**Entity node types** (LLM-extracted, `ENTITY_NODE_TYPES`):
`Concept`, `Project`, `Person`, `Event`, `Idea`

**NodeRAG node types** (programmatic, Phase 9C):
`Chunk` (sub-note section), `Relation` (edge-as-node), `Attribute` (property node)

**Semantic edge types** (LLM-extracted, `SEMANTIC_REL_TYPES`):
`RELATES_TO`, `DERIVED_FROM`, `CONTRADICTS`, `SUPPORTS`

**Structural edge types** (programmatic, Phase 9C–20):
`HAS_CHUNK` (Note→Chunk), `HAS_ATTRIBUTE` (Entity→Attribute), `CONTEXT_OF` (Relation→Entity), `INVOLVES` (HyperEdge→Entity), `LINKS_TO` (Note→Note, từ `[[wikilink]]` — Phase 20, 0 LLM)

Ràng buộc: `Triple.is_valid` chỉ cho phép `ENTITY_NODE_TYPES` + `SEMANTIC_REL_TYPES`; `Hyperedge` dùng `INVOLVES` edges.
`CONTRADICTS` có thể được trích bởi `sb extract`, dò qua `sb contradictions --detect`, hoặc resolved qua `insight.resolve_all_contradictions()`.

## 8. Definition of Done & chỉ số nghiệm thu

Một phase "done" khi: code chạy đúng theo lệnh ở mục 4, `pytest` + `ruff` xanh, và (Phase 1+) verify thủ công trong Obsidian.

**Hai nhóm chỉ số — đọc với sự nghi ngờ phù hợp:**

**Cấu trúc** (proxy, rẻ, deterministic — chạy mặc định `sb measure`). Đo *format & coverage*, KHÔNG đo chất lượng AI:

| Chỉ số | Cách đo | Target |
|---|---|---|
| Tỷ lệ tái sử dụng kiến thức | % note có wikilink nội bộ (body hoặc `related`) | > 40% |
| Tốc độ tìm kiếm | latency trung bình `_local_search` Neo4j | < 30 000 ms |
| Tag namespace compliance | % tag bắt đầu bằng `project/ area/ domain/ type/` | > 80% |
| PKG Coverage | **(intersection)** # title vault có :Note / # note vault, ≤100% | > 70% |
| Retrieval precision (top-5) | recall của `related` trong top-5 cosine (ground truth tự gán) | > 60% |

**Ngữ nghĩa** (LLM-as-judge — chỉ chạy `sb measure --semantic`, tốn LLM call). Đo *chất lượng output thực sự*:

| Chỉ số | Cách đo | Target |
|---|---|---|
| Tag quality | LLM chấm tag gợi ý 0–1 trên N note mẫu | > 0.70 |
| Blind QA (GraphRAG end-to-end) | LLM sinh Q từ note → `sb ask` → LLM judge đúng + cite nguồn | > 0.50 |

> **Lưu ý đọc số.** Vault hiện trống (dùng thật từ 2026-05-28) — chỉ số có ý nghĩa sau khi có ≥20 note thực tế. Chất lượng thực sự cần `--semantic` + vault lớn hơn + chạy nhiều lần. PKG Coverage fix intersection-based (≤100%) + `prune_orphan_notes`.

## 9. Guardrails cho AI agent

- ⛔ KHÔNG commit `.env` / API key. KHÔNG in API key ra log.
- ⛔ KHÔNG xoá/ghi đè note trong `vault/` mà chưa hỏi người dùng — đó là **dữ liệu thật của họ**. Khi sửa hàng loạt, làm trên bản sao hoặc xác nhận trước.
- ⚠️ Note nhạy cảm không gửi lên cloud LLM. Nếu nghi ngờ, hỏi.
- ✅ Chỉ dùng plugin Obsidian open-source, > 50K downloads.
- ✅ Test trước khi báo "done" (`uv run pytest && uv run ruff check .`).
- ✅ Giữ pipeline idempotent; thêm test cho mỗi module mới.
- ✅ Cập nhật trạng thái `[x]` ở mục 6 sau khi hoàn thành task.

## 10. Hành vi với "bộ não" (BẮT BUỘC)

### 10.1. Tra vault TRƯỚC khi search web

Người dùng đang xây "bộ não thứ hai". Khi user hỏi một câu kiến thức/kỹ thuật:

1. **LUÔN gọi `read_brain(query)` TRƯỚC TIÊN** để xem vault đã có chưa.
2. Nếu `read_brain` trả về `found: true` + context liên quan → **trả lời dựa trên vault**, trích nguồn note. Bổ sung web chỉ khi cần cập nhật/mở rộng.
3. Chỉ search web khi vault không có (`found: false`) hoặc thông tin trong vault rõ ràng thiếu/cũ.
4. Khi đã dùng vault, nói rõ: `(Từ vault: <tên note>)` để user biết kiến thức đến từ bộ não của họ.

> ⚠️ KHÔNG search web ngay lập tức khi chưa hỏi vault — đó là phá vỡ mục đích của dự án.

### 10.2. Hỏi lưu kiến thức mới

Mọi kiến thức học được nên được lưu lại, không để mất sau khi đóng hội thoại.

**Quy tắc:** Sau khi trả lời câu hỏi học thuật/kỹ thuật có giá trị tham khảo lại, **HỎI USER** trước khi lưu:

> "Bạn có muốn lưu kiến thức này vào vault không?"

Nếu user đồng ý (hoặc nói "có", "lưu đi", "save"), gọi `save_learning`. Nếu user không trả lời hoặc nói "không" → bỏ qua.

**Loại câu hỏi NÊN hỏi lưu:**
- Khái niệm kỹ thuật: "GraphRAG là gì?", "FSRS hoạt động thế nào?"
- So sánh / lựa chọn: "nên dùng A hay B?", "khác nhau giữa X và Y?"
- Cách làm / workflow: "làm thế nào để…?"
- Giải thích **dài hơn 3 dòng** có giá trị tham khảo lại

**KHÔNG hỏi lưu:** thao tác file, câu xác nhận ngắn, chit-chat.

**Cách gọi khi user đồng ý:**
```
save_learning(question, answer, tags=["domain/<chủ_đề>", "type/learning"], title)
```

Tags gợi ý: `domain/knowledge-graph`, `domain/ai`, `domain/engineering`, `domain/pkm`

**Tự gắn link (Phase 20):** `save_learning` tự thêm mục `## Liên quan` với `[[wikilink]]` tới note giống nhất (cosine embedding local, 0 LLM) → graph tự dựng kiểu Obsidian. Chạy `sb graph links` (hoặc `build_graph(links_only=True)`) để cập nhật cạnh `LINKS_TO` — KHÔNG cần LLM. Chỉ chạy `build_graph` đầy đủ (LLM) khi cần hỏi-đáp đa-hop sâu.

**Thông báo sau khi lưu:** `→ Đã lưu vào vault: 00_Inbox/<tên_file>.md (đã gắn link: [[...]])`
