---
source_count: 1
sources:
- 00_Inbox/2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc.md
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# LLM Wiki App (lucasastorian)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc.md`

**LLM Wiki App (lucasastorian)** là một bản cài đặt mã nguồn mở (open-source implementation) của mô hình [[LLM Wiki Pattern by Andrej Karpathy|LLM Wiki Pattern]] do Andrej Karpathy đề xuất, với trọng tâm đặc biệt vào việc **duy trì tự động (autonomous maintenance)**.

## Đặc điểm nổi bật
- **Kiến trúc 3 tỷ lệ (Three scales):**
  - *Cá nhân*: Một Wikipedia cá nhân tự động cập nhật những gì bạn đã đọc.
  - *Cho AI*: Lớp ngữ cảnh để [[Large Language Model|LLM]] áp dụng các mental models của riêng bạn khi làm việc cùng.
  - *Cho tổ chức*: Xây dựng lớp kiến thức doanh nghiệp (institutional memory) tự duy trì.
  
- **Tự bảo trì (Self-maintaining) qua Claude Routine:**
  - Ứng dụng khuyến khích thiết lập một "Claude Routine" chạy định kỳ (ví dụ: hàng đêm).
  - Routine này sẽ quét các file mới, highlight, note từ web clipper và tự động viết trang mới, cập nhật trang cũ, sửa liên kết chéo mà không cần bạn phải ra lệnh thủ công mỗi ngày.

- **Tích hợp MCP mạnh mẽ:**
  - Sử dụng giao thức **MCP (Model Context Protocol)** để kết nối trực tiếp với Claude Desktop, Claude Code, hoặc Codex.
  - Claude tương tác với wiki thông qua các công cụ cụ thể: `guide`, `list_knowledge_bases`, `search`, `read`, `create`, `edit`, `append`, `delete`, `lint`.

- **Kiến trúc VaultFS:**
  - Hỗ trợ cả hai chế độ: *Local* (lưu bằng SQLite + File hệ thống) và *Hosted* (Postgres + S3). MCP server và API đều giao tiếp qua lớp VaultFS chung này, giúp hành vi của Claude không đổi dù chạy ở chế độ nào.

- **Chrome Extension (Web Clipper):** Cho phép clip web, PDF, highlight văn bản và để lại comment. Các highlight này được Claude đọc qua MCP và fold vào wiki trong lần Routine tiếp theo.

## Sự khác biệt so với các bản khác
So với bản [[LLM Wiki App (nashsu)]] tập trung vào Desktop UI với [[Retrieval Augmented Generation|RAG]]/[[Vector Database|Vector search]] tích hợp, bản của **lucasastorian** tập trung mạnh vào **sự tự trị của Agent** (đặc biệt là Claude qua MCP) và việc lên lịch chạy định kỳ (Routine) để wiki thực sự "tự xây dựng" (builds itself) trong lúc bạn ngủ.

## Liên quan
- [[Log vận hành (wiki-log.md)]]
- [[Ba thao tác cốt lõi trong LLM Wiki]]
- [[Personal Knowledge Management]]
- [[Wiki Log]]
- [[atomicstrata-llm-wiki-compiler]]
- [[Purpose.md — Linh hồn của Wiki]]
- [[Wiki Compiler]]
- [[Wiki Compiler App (ussumant)]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Full-context KV cache inference]]
- [[Hermes 3 (LLM)]]
- [[AI Hermes (Nous Research)]]