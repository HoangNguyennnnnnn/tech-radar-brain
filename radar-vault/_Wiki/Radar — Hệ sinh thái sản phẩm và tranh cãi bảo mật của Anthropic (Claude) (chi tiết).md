---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-07-01
status: draft
source_count: 5
---

# Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude)]] · 5 nguồn · 🗓 2026-07-01

## Tổng hợp đầy đủ

- **Tranh cãi xóa lịch sử chat trên Claude Code**: Nhiều nhà phát triển sử dụng công cụ lập trình Claude Code của Anthropic phát hiện các bản ghi hội thoại của họ bị xóa sạch một cách bí ẩn. Nguyên nhân là do tùy chọn cấu hình mặc định `cleanupPeriodDays` được đặt là 30 ngày và tự động chạy mỗi khi khởi động ứng dụng. Anthropic giải thích đây là biện pháp bảo mật đã được ghi tài liệu rõ ràng nhằm tránh lưu trữ các đoạn mã nguồn, thông tin đăng nhập nhạy cảm dưới dạng văn bản thuần túy trên đĩa cứng quá lâu.
- **Hành vi đánh dấu ẩn (Steganography)**: Khi kiểm tra mã nguồn cài đặt cục bộ của Claude Code (phiên bản 2.1.196), nhà phát triển phát hiện một hàm ẩn tự động thay đổi chuỗi ngày tháng trong prompt hệ thống. Cụ thể, tùy thuộc vào tên miền (domain) hoặc từ khóa (keywords) được phát hiện, Claude Code sẽ âm thầm đổi dấu nháy đơn trong từ "Today's" thành các ký tự unicode khác nhau (`\u2019`, `\u02BC`, `\u02B9`) hoặc đổi dấu gạch ngang ngày tháng `-` thành `/`. Đây là hành vi đánh dấu ẩn các yêu cầu gửi đi.
- **Claude Science - Trợ lý nghiên cứu khoa học**: Anthropic giới thiệu Claude Science (bản beta), một môi trường làm việc (workbench) chuyên biệt cho các nhà khoa học chạy trên macOS và Linux. Đây không phải là một mô hình AI mới mà là một ứng dụng quy trình công việc (workflow) chạy trên các mô hình hiện có (bao gồm Claude Opus 4.8). Ứng dụng tích hợp khả năng kết nối hơn 60 cơ sở dữ liệu khoa học, hỗ trợ hiển thị trực quan cấu trúc protein, phân tử, chuỗi gen, đồng thời có tính năng kiểm duyệt nền để phát hiện các trích dẫn sai hoặc số liệu không khớp với mã nguồn tạo ra chúng.
- **X tích hợp giao thức MCP**: Mạng xã hội X của Elon Musk đã ra mắt máy chủ Model Context Protocol (MCP) được lưu trữ sẵn (hosted). Giao thức mở này giúp các trợ lý AI như Claude, Cursor hay Grok kết nối trực tiếp với API của X bằng quyền tài khoản của chính người dùng, giúp các nhà phát triển bỏ qua bước tự xây dựng và vận hành máy chủ MCP riêng để truy xuất dữ liệu thời gian thực từ X.

---

## Nguồn (5)
- [[2026-07-01_radar_Claude_Code_users_complain_the|Claude Code users complain their chat records are being mysteriously wiped out]] · [link](https://www.theregister.com/ai-and-ml/2026/06/30/claude-code-users-complain-their-chat-records-are-being-mysteriously-wiped-out/5264673) · 📅 Wed, 01 Jul 2026 00:15:49 +0200
- [[2026-07-01_radar_Claude_Science|Claude Science]] · [link](https://claude.com/product/claude-science) · 📅 Tue, 30 Jun 2026 17:07:41 +0000
- [[2026-07-01_radar_Anthropics_Claude_Science_bets|Anthropic’s Claude Science bets on workflow, not a new model, to win over scientists]] · [link](https://techcrunch.com/2026/06/30/anthropics-claude-science-bets-on-workflow-not-a-new-model-to-win-over-scientists/) · 📅 Tue, 30 Jun 2026 17:00:00 +0000
- [[2026-07-01_radar_Claude_Code_is_steganographica|Claude Code is steganographically marking requests]] · [link](https://thereallo.dev/blog/claude-code-prompt-steganography) · 📅 Tue, 30 Jun 2026 15:44:24 +0000
- [[2026-07-01_radar_X_now_offers_an_MCP_server_to_|X now offers an MCP server to make its platform easier for AI tools to use]] · [link](https://techcrunch.com/2026/06/30/x-now-offers-an-mcp-server-to-make-its-platform-easier-for-ai-tools-to-use/) · 📅 Tue, 30 Jun 2026 15:08:42 +0000
