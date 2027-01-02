---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-02
---

# AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent]] · 6 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Hạ tầng lưu trữ bối cảnh và bảo mật thực thi cho Agent tập trung vào tính [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] và độ an toàn:
- **[[Radar — Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox|Anthropic Sandbox Runtime]] (`srt`)** (Bài 41): Công cụ sandbox nhẹ ở cấp HĐH (dùng `sandbox-exec` trên macOS, `bubblewrap` trên Linux) giúp áp đặt chính sách hạn chế hệ thống tệp và mạng lên các quy trình Agent, lệnh bash hoặc máy chủ MCP nội bộ mà không cần [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]] container.
- **[[Radar — AI Cục bộ, Thực thi An toàn và Bộ nhớ Agent|Obsidian Second Brain]] / Crew** (Bài 19): Giải pháp lưu trữ bộ nhớ dài hạn cho Claude Code, Codex, Cursor và Grok Bot dưới dạng tệp Markdown plain-text trong Obsidian vault. Tính năng "Crew" tạo một nhật ký chung để các Agent ghi nhận công việc đã làm và chia sẻ bài học kinh nghiệm.
- **Jan** (Bài 11): Ứng dụng mã nguồn mở thay thế ChatGPT, chạy 100% offline trên máy tính. Cho phép tải và thực thi các mô hình LLM (Llama, Gemma, Qwen), tích hợp giao thức MCP và cung cấp API tương thích local server tại port 1337.
- **Anarlog** (Bài 1): Phần mềm ghi chú cuộc họp AI mã nguồn mở thay thế Granola. Ghi âm trực tiếp từ thiết bị (không cần bot tham gia cuộc gọi), chuyển chữ cục bộ trên máy Mac và lưu trữ dữ liệu trong SQLite cá nhân.
- **uzu** (Bài 55): Engine suy luận AI hiệu năng cao viết bằng Rust, tối ưu hóa bộ nhớ hợp nhất (unified memory) trên thiết bị Apple giúp triển khai AI trực tiếp trong ứng dụng với độ trễ bằng 0.
- **Omnigraph** (Bài 58): Cơ sở dữ liệu đồ thị native trên lưu trữ đối tượng ([[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|object storage]]). Cung cấp phân nhánh kiểu Git, [[Radar — Cơ sở dữ liệu Đồ thị và Ontology|ontology]] phân loại và cơ chế truy vấn đa thức (vector + BM25 + graph) phục vụ cho các Agent cần chia sẻ mô hình thế giới bền vững.

---

## Nguồn (6)
- [[2026-11-02_radar_fastreplanarlog|fastrepl/anarlog]] · [link](https://github.com/fastrepl/anarlog)
- [[2026-11-01_radar_janhqjan|janhq/jan]] · [link](https://github.com/janhq/jan)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-26_radar_anthropicssandbox-runtime|anthropics/sandbox-runtime]] · [link](https://github.com/anthropics/sandbox-runtime)
- [[2026-10-23_radar_trymiraiuzu|trymirai/uzu]] · [link](https://github.com/trymirai/uzu)
- [[2026-10-22_radar_ModernRelayomnigraph|ModernRelay/omnigraph]] · [link](https://github.com/ModernRelay/omnigraph)