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
MVP (Phase 0-1) ✅ • PKG/GraphRAG (Phase 2-5) ✅ • **MCP Server Bridge (Phase 6+)** — LLM qua Antigravity 2.0 thông qua MCP protocol (không quản lý API key), Neo4j local (Docker), Fallback chain (Antigravity → Ollama).

## 2. Tech stack

| Lớp | Lựa chọn |
|---|---|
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
| Memory decay | **SimpleMem** (auto-summarize rarely-accessed notes into community summaries) |
| Test / lint | **pytest**, **ruff** |
| Obsidian | Smart Connections, Dataview, Templater, Calendar, Obsidian Git, Spaced Repetition |

## 3. Cấu trúc repo

```
CLAUDE.md  README.md  Plan.md           # Plan.md = tài liệu SOTA gốc, không sửa
.env.example  pyproject.toml  docker-compose.yml
vault/                 # Bộ não thứ hai (Obsidian)
  00_Inbox/ 01_Projects/ 02_Areas/ 03_Resources/ 04_Archives/
  _Atomic/             # evergreen / single-concept notes
  _Templates/          # Templater: daily / atomic / project / weekly-digest
  _Meta/               # Dashboard Dataview + MOC
  .obsidian/           # community-plugins.json
tools/secondbrain/     # Python package (import là `secondbrain`)
  config.py vault_io.py llm.py embeddings.py cli.py
  tagging.py linking.py digest.py          # Phase 2
  extract.py graph.py community.py query.py # Phase 3
  measure.py                                # Phase 4
  review.py insight.py                      # Phase 5 (spaced rep + contradictions + insight)
  mcp_server.py causal_extractor.py         # Phase 6 (MCP bridge, causal RAG)
  insight_agent.py                          # Phase 8 (autonomous insights)
tools/prompts/         # prompt templates
tests/                 # pytest, mỗi module 1 file
scripts/measure.py     # Phase 4 (wrapper gọi secondbrain.measure)
docs/                  # workflow-diagram, plugin-setup, measurement-report
```

> Package nằm ở `tools/secondbrain/` nhưng import là `secondbrain` (cấu hình ở `[tool.hatch.build.targets.wheel] packages`).

## 4. Lệnh hay dùng

```bash
# Setup theo phase (base luôn nhẹ):
uv sync                              # Phase 0/1
uv sync --extra ai                   # + litellm, fastembed (Phase 2)
uv sync --extra ai --extra graph     # + neo4j, langchain (Phase 3)
cp .env.example .env                 # rồi điền API key

# Neo4j (Phase 3)
docker compose up -d neo4j           # http://localhost:7474 (neo4j/secondbrain)

# CLI
uv run sb init --create              # tạo cấu trúc vault
uv run sb validate                   # kiểm tra YAML mọi note
uv run sb tag --inbox                # Phase 2
uv run sb link <note>                # Phase 2
uv run sb digest                     # Phase 2
uv run sb extract --all --dry-run    # Phase 3
uv run sb graph build --all          # Phase 3 (kèm prune orphan note)
uv run sb graph communities          # Phase 3
uv run sb ask "..."                  # Phase 3
uv run sb measure                    # Phase 4 (chỉ cấu trúc — rẻ, không LLM)
uv run sb measure --semantic         # Phase 5: + LLM-as-judge (tốn LLM call)
uv run sb review [--apply]           # Phase 5: spaced repetition
uv run sb contradictions [--detect]  # Phase 5: liệt kê / dò mâu thuẫn
uv run sb insight [--save]           # Phase 5: narrative tuần

# Chất lượng — luôn chạy trước khi báo "done"
uv run pytest
uv run ruff check .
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

Trạng thái: **Phase 0 ✅ · Phase 1 ✅ · Phase 2 ✅ · Phase 3 ✅ · Phase 4 ✅ · Phase 5 ✅ · Phase 6 ⏳ · Phase 7 ⏳ · Phase 8 ⏳**. Đánh dấu `[x]` khi xong.

### Phase 0 — Scaffold & nền tảng ✅
- [x] `pyproject.toml` (uv) + cấu hình ruff/pytest
- [x] `config.py`, `llm.py` (litellm), `embeddings.py` (fastembed)
- [x] `cli.py` (Typer, mọi lệnh; Phase 2+ stub)
- [x] `.env.example`, `docker-compose.yml`, `README.md`, `docs/` stubs
- [x] Smoke test: `uv run sb --help`, `uv run pytest` xanh

### Phase 1 — Vault Foundation ✅
- [x] Cây thư mục PARA + `_Atomic`/`_Templates`/`_Meta`
- [x] 4 template Templater (daily 3 block `#capture`/`#process`/`#link`, atomic, project, weekly-digest)
- [x] `.obsidian/community-plugins.json` + `docs/plugin-setup.md`
- [x] 12 atomic note mẫu + project/area/resource/inbox/digest (đúng schema, liên kết chéo; `sb validate` = 17 note hợp lệ)
- [x] Dashboard Dataview trong `_Meta`
- [x] `vault_io.py` parse + `validate_frontmatter` (+ test) — `sb init`, `sb validate`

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
- [x] **A1 — Fix PKG Coverage**: intersection-based (≤100%); `graph.existing_note_titles` + `prune_orphan_notes` (gọi cuối `sb graph build --all`)
- [x] **A2 — LLM fallback chain**: `SB_LLM_FALLBACK` (csv litellm ids) → `llm.complete()` tự chuyển sang Ollama khi cloud 429/auth
- [x] **B — Semantic eval**: `sb measure --semantic` chạy `eval_tag_quality` (LLM-as-judge) + `eval_blind_qa` (GraphRAG end-to-end QA); tách 2 nhóm "Cấu trúc" / "Ngữ nghĩa"
- [x] **D1 — `sb review`**: spaced repetition theo `confidence` (low 7d/medium 21d/high 60d, override `SB_REVIEW_INTERVALS`); `--apply` cập nhật `last_reviewed`
- [x] **D2 — `sb contradictions`**: liệt kê cạnh CONTRADICTS, `--detect` dùng LLM dò mới qua cặp note top-related
- [x] **D3 — `sb insight`**: narrative tuần (chủ đề gần đây + community + note quá hạn); `--save` lưu `_Meta/Insight_YYYY-Www.md`
- [x] Tests: `test_review`, `test_insight`, `test_llm` + cập nhật `test_measure` (94 unit test xanh)

### Phase 6 — Antigravity MCP Server Bridge ⏳
- [ ] **MCP Server**: `mcp_server.py` — JSON-RPC stdio handler với tools `read_brain`, `reflect_to_brain`, `search_graph`, `list_notes`, `get_contradiction_pairs`
- [ ] **Antigravity Config**: `antigravity.config.js` — register MCP server (`uv run python tools/secondbrain/mcp_server.py`)
- [ ] **Graceful Fallback**: Neo4j offline → empty results; embedding missing → BM25 fallback
- [ ] **Tests**: `test_mcp_server.py` (mock Antigravity calls, verify JSON schema); end-to-end startup

### Phase 7 — Deep Graph Reasoning (Hyper-RAG + Causal) ⏳
- [ ] **Causal Extraction**: `causal_extractor.py` — LLM trích `(Problem)→[CAUSED_BY]→(Cause)→[SOLVED_BY]→(Solution)` + node types `RootCause`, `Decision`, `Trade-off`
- [ ] **Hybrid Search**: Upgrade `query.py` combine BM25 (keyword) + Vector (semantic) + Graph (relational); merge results by score
- [ ] **Auto-relink Agent**: `sb auto-relink [--dry-run]` — Antigravity gọi đêm để dọn dẹp orphan notes, auto-tag, auto-move to `_Atomic`
- [ ] **Tests**: `test_causal_extraction.py`, `test_hybrid_search.py` (perf < 500ms); verify causal triple format

### Phase 8 — Autonomous Insights & Weekly Narrative ⏳
- [ ] **Insight Agent**: `insight_agent.py` — detect new concepts, orphans, contradictions, overdue reviews; output JSON report
- [ ] **Weekly Narrative**: Upgrade `insight.py` — human-readable synthesis "Tuần này tập trung vào X concept, Y contradiction phát hiện, Z note quá hạn"; auto-save `_Meta/Narrative_2026_W{week}.md`
- [ ] **Decision Records**: Weekly run `sb contradictions --detect` → create `_Meta/Decisions_YYYY_Www.md` explaining rationale behind contradictions
- [ ] **Tests**: `test_insight_agent.py`, `test_weekly_narrative.py` (format + relevance); end-to-end full week → narrative generated

## 7. Schema PKG (Phase 3)

- **Node types:** `Concept`, `Project`, `Person`, `Event`, `Idea` (+ `Note` cho note gốc, để truy vết nguồn).
- **Edge types:** `RELATES_TO`, `DERIVED_FROM`, `CONTRADICTS`, `SUPPORTS` (+ `MENTIONS` từ Note → entity).
- Ràng buộc qua `ALLOWED_NODE_TYPES` / `ALLOWED_REL_TYPES` (frozensets ở [extract.py](tools/secondbrain/extract.py)); LLM trả JSON, parser validate trước khi upsert.
- `CONTRADICTS` có thể được trích bởi `sb extract`, hoặc dò chuyên biệt qua `sb contradictions --detect` (Phase 5).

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

> **Lưu ý đọc số.** Trên seed vault 17 note, các con số cấu trúc là proxy — *cái dễ đo*, không phải chất lượng AI thật. Chất lượng thực sự cần `--semantic` + vault lớn hơn + chạy nhiều lần. PKG Coverage trước Phase 5 *từng báo >100%* do `:Note` rác từ build cũ — đã fix bằng intersection-based + `prune_orphan_notes`.

## 9. Guardrails cho AI agent

- ⛔ KHÔNG commit `.env` / API key. KHÔNG in API key ra log.
- ⛔ KHÔNG xoá/ghi đè note trong `vault/` mà chưa hỏi người dùng — đó là **dữ liệu thật của họ**. Khi sửa hàng loạt, làm trên bản sao hoặc xác nhận trước.
- ⚠️ Note nhạy cảm không gửi lên cloud LLM. Nếu nghi ngờ, hỏi.
- ✅ Chỉ dùng plugin Obsidian open-source, > 50K downloads.
- ✅ Test trước khi báo "done" (`uv run pytest && uv run ruff check .`).
- ✅ Giữ pipeline idempotent; thêm test cho mỗi module mới.
- ✅ Cập nhật trạng thái `[x]` ở mục 6 sau khi hoàn thành task.
