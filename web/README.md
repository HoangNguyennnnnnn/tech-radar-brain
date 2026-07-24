# Bộ Não — Control Panel (web cục bộ)

Mặt tiền web cho **Bộ Não Thứ Hai** (LLM-Wiki). Chạy **localhost**, kết nối với vault Obsidian
của bạn. Engine Python vẫn là "bộ não"; web chỉ là lớp mặt tiền gọi lại nó.

> ⚠️ Bản web này TÁI LẬP tính năng từng bị gỡ 2026-07-19 — nhưng bằng stack khác (Next.js) theo
> yêu cầu chủ dự án. Nó **cộng thêm**, không thay Obsidian/CLI/MCP; xoá cả thư mục `web/` là gỡ sạch.

## Chạy

```bash
# 1 lần
cd web
npm install

# mỗi lần dùng
npm run dev        # → mở http://127.0.0.1:8765
```

Yêu cầu: **Node 18+**, **uv** (đã có sẵn cho engine Python), và `.env` ở gốc repo có
`GEMINI_API_KEY` (cho nút "Hỏi" — vì `.env` để `SB_LLM_MODEL=antigravity` chỉ chạy trong IDE, web
tự override sang Flash-Lite `gemini/gemini-3.5-flash-lite`, fallback Claude Haiku).

## Kiến trúc (vì sao 2 lớp)

```
Trình duyệt ─→ Next.js (Node)
                 ├─ đọc/ghi thẳng vault/*.md  (nhanh: list, đọc trang, radar, status)
                 └─ spawn Python web_bridge  (cần engine: Hỏi/Search/Thêm nguồn/Lint)
                        └─ tools/secondbrain/*  (wiki.answer, wiki.search, capture, lint)
Kết nối Obsidian = cùng thao tác trên thư mục vault/ + link obsidian:// để mở trang.
```

- **Node-native** (fs): `/api/pages` `/api/page` `/api/radar` `/api/status` — tức thì.
- **Cầu Python** (`secondbrain.web_bridge`): `/api/ask` `/api/search` `/api/capture` `/api/ingest`
  + `/api/status?lint=1`. Spawn `uv run --extra ai … python -m secondbrain.web_bridge`, trao đổi JSON.

## 4 chức năng

| Tab | Làm gì |
|---|---|
| **Hỏi** | `wiki.answer` → câu trả lời tổng hợp + trích `[[nguồn]]`; đổi kho Cá nhân ↔ Radar |
| **Thêm nguồn** | dán URL **hoặc kéo-thả file** (`.pdf .docx .xlsx .pptx .md .txt .csv .json…`) → `00_Inbox` → nút "Tổng hợp" (`wiki.ingest`) thành trang wiki |
| **Duyệt** | list + đọc trang (render `[[link]]` bấm được, mở trong panel) + "Mở trong Obsidian" |
| **Radar** | duyệt kho tech-radar (repo/paper/công nghệ mới gom theo chủ đề) |
| **Trạng thái** | số trang/nguồn/chủ đề + "Kiểm tra sức khoẻ" (lint: link gãy/mồ côi/stale) |

## Cấu hình (tuỳ chọn)

Copy `.env.local.example` → `.env.local` chỉ khi auto-detect sai (đường dẫn uv, model LLM, repo root).
Mặc định đã hợp lý — thường không cần.

## Bảo mật

Bind `127.0.0.1` (chỉ máy bạn), không phơi ra mạng. Chống path-traversal khi đọc trang.
`node_modules/`, `.next/`, `.env.local` **không** commit (xem `.gitignore`).
