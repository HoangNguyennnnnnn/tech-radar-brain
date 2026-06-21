---
type: guide
tags: [type/guide, domain/dev]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Tham chiếu — Cấu hình & cài đặt

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]].

## Cài đặt
```bash
uv sync                  # base: CLI markdown (validate, lint, search BM25)
uv sync --extra ai       # + litellm (ingest/ask) + fastembed (cosine search/link)
uv sync --extra pdf      # + pypdf (đọc .pdf)
uv run sb init --create  # tạo PARA + _Atomic + _Wiki
```

## Biến môi trường (`.env`, prefix `SB_`) — file `config.py`
| Biến | Ý nghĩa |
|---|---|
| `SB_LLM_MODEL` | Model cho ingest/ask. `antigravity` = để agent lo; hoặc model litellm (`ollama/...`, `gpt-...`) |
| `SB_LLM_FALLBACK` | Model dự phòng khi model chính lỗi (xịn → rẻ) |
| `SB_EMBEDDING_MODEL` | Mặc định `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` (đa ngữ: Việt/Anh/Nhật) |
| `SB_VAULT_PATH` | Đường dẫn vault (mặc định `./vault`) |

> ⚠️ `bge-m3` **không** được fastembed hỗ trợ → dùng `paraphrase-multilingual-mpnet-base-v2`.
> ⛔ KHÔNG commit `.env` / API key (đã gitignore).

## Chế độ chạy
- **Antigravity / Claude (agent)**: `SB_LLM_MODEL=antigravity` — xem [[Kiến trúc — Hai chế độ chạy]].
- **CLI tự động**: đặt `SB_LLM_MODEL` = Ollama/API để `sb wiki ingest|ask` tự chạy.

## 13 MCP tools (cho agent)
`read_brain` · `reflect_to_brain` · `save_learning` · `list_notes` · `wiki_ingest` · `wiki_query` ·
`wiki_save` · `wiki_update` · `wiki_supersede` · `wiki_lint` · `wiki_dream` · `capture_from_url` ·
`capture_file`. Bảng mô tả: [[Hướng dẫn — Lệnh & MCP tools]]. Cách nối client: [[Tong-quan-ve-MCP-Second-Brain]].

## Nightly tự trị
`.github/workflows/nightly.yml` — cron `dream`+`lint`+`index`, commit báo cáo. Kích hoạt khi repo có remote.
