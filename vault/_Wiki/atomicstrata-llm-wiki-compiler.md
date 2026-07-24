---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# atomicstrata-llm-wiki-compiler

atomicstrata/llm-wiki-compiler là một công cụ mã nguồn mở (compiler) hiện thực hóa [[LLM Wiki Pattern by Andrej Karpathy]], chuyển đổi các tài liệu thô (papers, notes, README, transcripts, PDFs, URL) thành một hệ thống [[Knowledge base]] kiểu wiki bằng Markdown có khả năng truy xuất nguồn gốc (citation-traceable), liên kết chéo và phục vụ cho [[AI Agent]].

### Các tính năng và kiến trúc chính
- **Pipeline hai pha**: Trích xuất các concept từ tài liệu thô, sau đó sinh ra các trang được định kiểu gồm: *concept*, *entity*, *comparison* và *overview*.
- **Truy hồi lai (Hybrid Retrieval)**: Kết hợp tìm kiếm semantic chunk, [[Thuật toán — BM25|BM25]] reranking và mở rộng đồ thị liên kết wikilink (`...`) để tạo gói bằng chứng gọn gàng cho [[AI Agent]] và các truy vấn.
- **Trình duyệt cục bộ**: Lệnh `llmwiki view` mở giao diện trình duyệt đọc-chỉ-định (read-only UI) tích hợp tìm kiếm, metadata trang, khám phá đồ thị và huy hiệu độ tươi của nguồn.
- **Chính sách kiểm duyệt (Review Policy)**: Giữ lại các trang tự sinh để kiểm duyệt thủ công khi gặp rủi ro về độ tin cậy, mâu thuẫn, schema hoặc nguồn gốc.
- **Sửa chữa độ tươi (Freshness Repair)**: Lệnh `llmwiki lint`, `llmwiki next` và `llmwiki refresh --stale` giúp phát hiện và sửa chữa các trang cũ/mồ côi mà không cần biên dịch lại toàn bộ nguồn mới không liên quan.
- **Hệ thống đánh giá (Eval Harness)**: Cung cấp điểm số sức khỏe, độ phủ/độ chính xác của trích dẫn, thống kê ngữ liệu và delta hồi quy.
- **Tích hợp MCP (Model Context Protocol) và SDK**: Cung cấp `llmwiki serve` để phơi bày các công cụ ingest, compile, query, lint, eval... cho các [[AI Agent]] hỗ trợ MCP, đồng thời cung cấp TypeScript SDK (`createWiki`).
- **Hỗ trợ [[Open Knowledge Format (OKF)]]**: Cho phép xuất/nhập gói tri thức di động theo chuẩn Google Cloud.

### Cấu trúc dự án
- `sources/`: Lưu các tệp nguồn thô.
- `wiki/`: Lưu các trang markdown đã biên dịch (`concepts/`, `queries/`, `index.md`).
- `.llmwiki/`: Lưu cấu hình, schema, trạng thái (state.json), các ứng viên chờ duyệt (`candidates/`), lịch sử đánh giá và nhật ký (`log.md`).

## Liên quan
- [[QMD (Local Search Engine)]]
- [[Claude Code]]
- [[Wiki Index]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Compiler]]
- [[Wiki Compiler App (atomicstrata)]]