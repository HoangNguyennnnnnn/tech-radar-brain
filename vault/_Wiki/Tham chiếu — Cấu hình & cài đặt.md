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

# Tham chiếu — Cấu hình & cài đặt

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]].

## Cài đặt
```bash
uv sync --extra ai       # litellm (ingest/ask) + fastembed (cosine search/link)
uv sync --extra pdf      # + pypdf (đọc .pdf)
uv run sb setup          # wizard: .env + model embed + MCP merge + Obsidian
uv run sb init --create  # PARA + _Atomic + _Wiki
```

## Biến môi trường (`.env`, prefix `SB_`) — `config.py`

| Biến | Ý nghĩa |
|---|---|
| `SB_LLM_MODEL` | Model mặc định (`task=default`). Mặc định code: `gemini/gemini-3.6-flash`. `antigravity` = IDE giữ LLM |
| `SB_LLM_COMPILE` | Suy luận nặng: ingest 2-phase (compile), consolidate, answer, WiCER verify |
| `SB_LLM_CHEAP` | Batch rẻ: extract facts (phase 1), radar, probe |
| `SB_LLM_PRIVACY` | Note nhạy cảm → model local (`ollama/...`) |
| `SB_LLM_FALLBACK` | Chuỗi model dự phòng (csv litellm) khi hết quota / 429 |
| `SB_RERANKER` | `1` = [[Thuật toán — Reranker (Cross-Encoder)|cross-encoder]] [[Thuật toán — Reranker (Cross-Encoder)|re-rank]] search/ask (mặc định ON, quality-max). Tắt: `0` |
| `SB_EMBEDDING_MODEL` | Mặc định `onnx-community/embeddinggemma-300m-ONNX` — xem [[Thuật toán — Embeddings (EmbeddingGemma)]] |
| `SB_VAULT_PATH` | Đường dẫn vault (mặc định `<repo>/vault`) |

**Web worker** (`web/lib/engine.ts`) override thêm: `SB_WEB_LLM_MODEL`, `SB_WEB_COMPILE_MODEL`, `SB_WEB_CHEAP_MODEL` — cùng họ Flash đầy đủ, tách bucket quota.

> ⚠️ Đổi embedder: mpnet (nhanh ~20%, chất thấp hơn) · Qwen3 (đa-hop EN mạnh, CPU 3.5× chậm).
> ⛔ KHÔNG commit `.env` / API key.

## Quality-max (mặc định hệ thống, 2026-07-24)

### Nạp wiki (ingest)
```
raw → chunk (song song) → extract facts (cheap) → compile từ facts (compile) → WiCER probe→pin→recompile
```
- **2-phase** và **[[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER]]** mặc định **BẬT** (CLI, web, MCP khi không phải `antigravity`).
- Tắt nhanh: `sb wiki ingest <note> --no-verify --one-shot`.
- Facts cache: `_Wiki/_meta/.source_facts/` (tái dùng khi nguồn không đổi).
- Không trần cắt nguồn (`_SRC_LIMIT=None`); chunk chỉ để extract song song.

### Hỏi đáp (query)
```
wiki hybrid search → (thiếu / "cụ thể hơn") → quét 00_Inbox RAW → pin fact → merge wiki
```
- **[[Thuật toán — Multi-hop & Bandit|Đa bước]]** (`multihop`): [[Thuật toán — Multi-hop & Bandit|compositional retrieval]] — đi theo `link` (mặc định ON trên web + CLI).
- **Chính xác cao** (`rerank` / `SB_RERANKER=1`): CE re-score top-20.
- **Reactive [[CEGAR (Counterexample-Guided Abstraction Refinement)|CEGAR]]**: `raw_fallback` + `refine` mặc định ON (`sb wiki ask`).

## Multi-AI routing
`llm.complete(..., task=...)` → `Settings.model_for(task)`:

| task | Việc | Gợi ý model |
|---|---|---|
| `compile` | ingest phase 2, answer, consolidate, WiCER | Flash mạnh (`SB_LLM_COMPILE`) |
| `cheap` | extract facts, radar gom tin | Flash bucket khác (`SB_LLM_CHEAP`) |
| `privacy` | note nhạy cảm | local (`SB_LLM_PRIVACY`) |
| `default` | còn lại | `SB_LLM_MODEL` |

Mọi task đều qua `SB_LLM_FALLBACK` khi model chính lỗi.

## Chế độ chạy
- **[[Antigravity]] / Claude (agent)**: `SB_LLM_MODEL=antigravity` — xem [[Kiến trúc — Hai chế độ chạy]].
- **CLI / web worker tự động**: đặt model litellm thật → `sb wiki ingest|ask` chạy full pipeline.

## 15 MCP tools (cho agent)
`read_brain` · `reflect_to_brain` · `save_learning` · `list_notes` · `wiki_ingest` · `wiki_query` ·
`wiki_ask` · `wiki_read` · `wiki_save` · `wiki_update` · `wiki_supersede` · `wiki_lint` · `wiki_dream` ·
`capture_from_url` · `capture_file`.

Bảng mô tả: [[Hướng dẫn — Lệnh & MCP tools]]. Kết nối client: [[Tong-quan-ve-MCP-Second-Brain]].

## Lệnh hay dùng
```bash
sb wiki ingest <note>              # 2-phase + WiCER (mặc định)
sb wiki ingest <note> --force      # nạp lại dù ledger đã có
sb wiki ask "<câu hỏi>"            # multihop + raw-fallback mặc định ON
sb wiki search "<từ>"              # hybrid + graph boost; rerank nếu SB_RERANKER=1
sb wiki lint                       # broken/orphan/mâu thuẫn
sb wiki gate                       # pre-commit: chặn link gãy
```

## Nightly tự trị
`.github/workflows/nightly.yml` — cron `dream`+`lint`+`index`, commit báo cáo. Kích hoạt khi repo có remote.
Scripts Windows: `scripts/nightly.ps1` + `scripts/schedule-nightly.ps1` (02:00).