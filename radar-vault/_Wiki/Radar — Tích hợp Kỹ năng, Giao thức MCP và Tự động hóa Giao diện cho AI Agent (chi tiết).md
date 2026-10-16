---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-16
---

# Tích hợp Kỹ năng, Giao thức MCP và Tự động hóa Giao diện cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tích hợp Kỹ năng, Giao thức MCP và Tự động hóa Giao diện cho AI Agent]] · 7 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Thêm thị giác cho mô hình văn bản**: `modlens` giải quyết điểm yếu thiếu khả năng xử lý ảnh của các mô hình chat DeepSeek và GLM bằng cách chuyển đổi hình ảnh dán trực tiếp thành dữ liệu cấu trúc JSON (OCR, bố cục, ngữ nghĩa) thông qua công cụ `modlens_read_image`.
- **Cá nhân hóa kỹ năng Agent**: `dot-skill` đạt cột mốc 20.000 sao trên GitHub, hỗ trợ cài đặt toàn cục hoặc theo dự án trong thư mục `.dsh/skills/` để gọi trực tiếp qua lệnh `/dot-skill`. Obsidian cũng có bộ kỹ năng `obsidian-skills` giúp Agent tương tác với định dạng Markdown và JSON Canvas của Obsidian.
- **Khám phá nội dung riêng tư**: `OpenBiliClaw` hoạt động hoàn toàn trên máy cục bộ (SQLite), tự động xây dựng chân dung tâm lý người dùng qua các phản hồi để chủ động tìm kiếm nội dung trên các nền tảng mạng xã hội. Phiên bản mới đăng ký 22 công cụ Agent Bridge trong DeepSeek Harness.
- **Kết nối dữ liệu quy mô lớn**: `apify-mcp-server` hỗ trợ các máy khách như Claude Code, Cursor truy xuất dữ liệu web. Máy chủ lưu trữ (hosted) tại `mcp.apify.com` hỗ trợ suy luận lược đồ đầu ra (output schema inference) và tích hợp thanh toán qua Skyfire hoặc AGI.
- **Kiểm thử giao diện không cần Selector**: `Midscene.js` sử dụng ảnh chụp màn hình để tương tác với các phần tử UI (kể cả thẻ `<canvas>` hay iframe chéo nguồn), giúp giảm thiểu việc bảo trì mã kiểm thử khi cấu trúc trang thay đổi. Midscene Skills cũng đã hỗ trợ điều khiển các nền tảng thông qua OpenClaw.

## Nguồn (7)
- [[2026-08-16_radar_liustackmodlens|liustack/modlens]] · [link](https://github.com/liustack/modlens)
- [[2026-08-16_radar_whiteguo233OpenBiliClaw|whiteguo233/OpenBiliClaw]] · [link](https://github.com/whiteguo233/OpenBiliClaw)
- [[2026-08-16_radar_titanwingscolleague-skill|titanwings/colleague-skill]] · [link](https://github.com/titanwings/colleague-skill)
- [[2026-08-15_radar_every-appopen-seo|every-app/open-seo]] · [link](https://github.com/every-app/open-seo)
- [[2026-08-14_radar_kepanoobsidian-skills|kepano/obsidian-skills]] · [link](https://github.com/kepano/obsidian-skills)
- [[2026-08-14_radar_apifyapify-mcp-server|apify/apify-mcp-server]] · [link](https://github.com/apify/apify-mcp-server)
- [[2026-08-13_radar_web-infra-devmidscene|web-infra-dev/midscene]] · [link](https://github.com/web-infra-dev/midscene)