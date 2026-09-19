---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-13'
---

# Giao thức MCP & Bảo mật cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức MCP & Bảo mật cho AI Agent]] · 7 nguồn · 🗓 2026-07-23

## Tổng hợp đầy đủ

- **[[Radar — Giao thức MCP & Bảo mật cho AI Agent|OpenShell]] (42)**: Dự án của [[NVIDIA]] cung cấp runtime an toàn, riêng tư cho [[AI Agent]] tự trị. Sử dụng môi trường [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|sandbox]] (Docker, Podman, [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)|MicroVM]]) và chính sách YAML để ngăn chặn rò rỉ dữ liệu, truy cập file trái phép hoặc hoạt động mạng không kiểm soát.
- **Corsair (30)**: Lớp tích hợp hợp nhất cho phép Agent kết nối an toàn với các ứng dụng (như Google Drive, Gmail) mà không cần thấy thông tin đăng nhập. Corsair sẽ chặn các hành động nhạy cảm (như gửi email) và gửi yêu cầu phê duyệt đến người dùng trước khi thực thi.
- **DBX (9)**: Trình quản lý cơ sở dữ liệu siêu nhẹ (20 MB, không cần Java/Python/Chromium) hỗ trợ hơn 70 loại [[Radar — Nền tảng & Công cụ quản trị doanh nghiệp|database]], tích hợp sẵn AI trợ lý và [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]] Server để các AI Agent (Claude Code, Cursor, Windsurf) có thể truy vấn trực tiếp.
- **wigolo (44)**: Công cụ tìm kiếm, cào và nghiên cứu web cục bộ qua MCP cho AI Agent, hoạt động không cần API key hay điện toán đám mây, lưu trữ hoàn toàn tại thư mục cục bộ `~/.wigolo/`.
- **Crawl4AI (1)**: Công cụ cào và trích xuất dữ liệu web mã nguồn mở, tối ưu cho LLM (chuyển đổi web thành Markdown sạch cho RAG và agent). Phiên bản v0.9.2 sửa lỗi rò rỉ bộ nhớ, v0.9.0 bảo mật máy chủ Docker API theo mặc định, và v0.8.7 vá các lỗ hổng nghiêm trọng (RCE, SSRF, bypass xác thực).
- **open-seo (26)**: Giải pháp thay thế mã nguồn mở cho Semrush/Ahrefs, hỗ trợ [[Radar — Giao thức MCP & Bảo mật cho AI Agent|MCP]] server và [[Radar — Công cụ bổ trợ và Kiểm soát cho AI Coding Agent|Agent Skills]] để các AI Agent như [[Radar — Hệ sinh thái AI Agent & Khung điều phối cho Lập trình|Claude Code]] tự động thực hiện các tác vụ SEO (nghiên cứu từ khóa, theo dõi thứ hạng, kiểm tra trang web).
- **[[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn|AstrBot]] (49)**: Khung phát triển chatbot AI tích hợp nhiều nền tảng nhắn tin (WeChat, Telegram, Slack), hỗ trợ MCP, sandbox an toàn cho việc thực thi code/shell và nén ngữ cảnh tự động.

---

## Nguồn (7)
- [[2026-07-23_radar_unclecodecrawl4ai|unclecode/crawl4ai]] · [link](https://github.com/unclecode/crawl4ai)
- [[2026-07-23_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-23_radar_every-appopen-seo|every-app/open-seo]] · [link](https://github.com/every-app/open-seo)
- [[2026-07-23_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-07-23_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-07-23_radar_KnockOutEZwigolo|KnockOutEZ/wigolo]] · [link](https://github.com/KnockOutEZ/wigolo)
- [[2026-07-23_radar_AstrBotDevsAstrBot|AstrBotDevs/AstrBot]] · [link](https://github.com/AstrBotDevs/AstrBot)

## Liên quan
- [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent]]
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]]
- [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]]
- [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent]]
- [[Radar — Giao thức & Hạ tầng cho AI Agent]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn]]