---
source_count: 2
sources: ["2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Wiki Compiler App (ussumant) là plugin cho Claude Code giúp biên dịch codebase thành tài liệu Wiki cô đọng, tiết kiệm token và cung cấp chỉ báo độ tin cậy."
aliases: []
---

# Wiki Compiler App (ussumant)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud.md`

Dự án của **ussumant** là một bản cài đặt của mô hình [[Wiki Compiler]] và [[LLM Wiki Pattern by Andrej Karpathy]], được thiết kế dưới dạng một **Plugin cho [[Claude Code]]** (và tương thích với Codex).

## Đặc điểm nổi bật
- **Codebase Mode:** Không chỉ xử lý các file Markdown hay ghi chú, công cụ này có khả năng quét toàn bộ một kho mã nguồn (Codebase). Nó tự động tìm các file như `README.md`, `ARCHITECTURE.md`, file định nghĩa API, cấu hình Docker... để biên dịch thành một tài liệu kiến trúc tổng thể.
- **Tiết kiệm 90% Token:** Bằng cách biến hàng nghìn dòng code và log thành một vài trang Wiki cô đọng, [[Large Language Model|LLM]] chỉ cần đọc `INDEX.md` và các trang tóm tắt, giúp giảm đáng kể chi phí token mỗi lần khởi động phiên chat mới.
- **Coverage Indicators (Chỉ báo mức độ bao phủ):** Mỗi phần trong Wiki đều được AI gắn thẻ độ tin cậy (ví dụ: `[coverage: high -- 15 sources]`). Tính năng này giúp người đọc biết được đoạn nào có thể tin tưởng hoàn toàn vào Wiki, đoạn nào thiếu thông tin và cần phải quay lại đọc file mã nguồn gốc.
- **Graph Visualization:** Tích hợp tính năng vẽ [[Knowledge Graph]] trực tiếp trên trình duyệt bằng giao diện Canvas để khám phá các kết nối.
- **Auto-Sync Bookmarks:** Cung cấp công cụ lấy tự động (fetch) các bài lưu từ mạng xã hội X (Twitter) hay Readwise để biến chúng thành tài nguyên thô ([[Raw sources]]).

## Cập nhật [2026-07-24]

Wiki Compiler App (ussumant) (còn gọi là `llm-wiki-compiler`) là một plugin tương thích với [[Claude Code]] và Codex, được thiết kế để biên dịch các tệp markdown tản mạn hoặc toàn bộ mã nguồn (`codebase`) thành một hệ thống Wiki dựa trên chủ đề theo [[LLM Wiki Pattern by Andrej Karpathy]].

== Tổng quan về tính năng
Công cụ này giúp giảm đáng kể chi phí ngữ cảnh (context cost) — khoảng 90% — bằng cách cho phép [[AI Agent]] đọc Wiki đã tổng hợp thay vì phải quét hàng trăm tệp thô trong mỗi phiên làm việc. Kiến trúc này dựa trên nguyên lý tri thức tích lũy thay vì phân mảnh.

Các thành phần và lệnh chính trong workflow:
- [[Tool — Capture (nạp nguồn)]] (`/wiki-capture`): Thêm liên kết kèm ngữ cảnh vào Wiki.
- [[Tool — Ingest & WiCER]] (`/wiki-ingest`): Nạp một tệp đơn lẻ mang tính tương tác.
- Biên dịch hàng loạt (`/wiki-compile`): Biến đổi nguồn thô thành các bài viết chủ đề.
- Khởi tạo (`/wiki-init`): Tự động phát hiện cấu trúc thư mục, hỗ trợ cả chế độ dự án tri thức lẫn **Codebase Mode**.
- [[Tool — Truy hồi (Search, Query, Ask)]] (`/wiki-search`, `/wiki-query`): Tìm kiếm và vấn đáp trên Wiki đã tổng hợp.
- [[Tool — Lint & Hygiene]] (`/wiki-lint`): Kiểm tra sức khỏe và tính toàn vẹn của Wiki.

== Global và Local Wikis
Plugin hỗ trợ hai lớp lưu trữ:
- **[[Global wiki]]**: Thường nằm tại `~/Knowledge`, dùng cho các liên kết chéo toàn cục, ý tưởng, nghiên cứu, sách báo và các pattern tái sử dụng.
- **Local wiki**: Nằm tại thư mục hiện tại của repository chứa tệp `.wiki-compiler.json`, dùng cho kiến trúc đặc thù của dự án, quyết định thiết kế và tài liệu vận hành.

== Codebase Mode (v2.0+)
Cho phép sinh Wiki trực tiếp từ mã nguồn thay vì chỉ tệp markdown. Hệ thống tự động quét:
- **Documentation**: `README.md`, `CLAUDE.md`, `ARCHITECTURE.md`.
- **API contracts**: Định nghĩa API (`*.proto`, `openapi.yaml`).
- **Decision records**: Các bản ghi quyết định (`ADR-*.md`).
- **Infrastructure & Operations**: Cấu hình Docker, runbook, CHANGELOG.
Đối với các monorepo, công cụ tự động phát hiện ranh giới dịch vụ dựa trên tệp cấu hình (`package.json`, `go.mod`) để tạo các bài viết chủ đề riêng biệt cho từng service.

Xem thêm các công cụ tương tự tại [[Wiki Compiler]] App (lucasastorian), [[Wiki Compiler]] App (nashsu), và [[Wiki Compiler App (zhangpelf)]].

## Liên quan
- [[LLM Wiki Compiler]]
- [[ussumantllm-wiki-compiler-github-repository]]
- [[Claude Code]]
- [[Wiki Compiler App (atomicstrata)]]
- [[LLM Wiki App (lucasastorian)]]
- [[LLM Wiki App (nashsu)]]