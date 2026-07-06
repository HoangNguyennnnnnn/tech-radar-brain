---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-07-06'
---

# Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude)]] · 9 nguồn · 🗓 2026-07-05

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, tích hợp đầy đủ thông tin cũ và mới theo đúng các yêu cầu của bạn:

*   **Tranh cãi xóa lịch sử chat trên Claude Code**: Nhiều nhà phát triển sử dụng công cụ lập trình Claude Code của Anthropic phát hiện các bản ghi hội thoại của họ bị xóa sạch một cách bí ẩn. Nguyên nhân là do tùy chọn cấu hình mặc định `cleanupPeriodDays` được đặt là 30 ngày và tự động chạy mỗi khi khởi động ứng dụng. Anthropic giải thích đây là biện pháp bảo mật đã được ghi tài liệu rõ ràng nhằm tránh lưu trữ các đoạn mã nguồn, thông tin đăng nhập nhạy cảm dưới dạng văn bản thuần túy trên đĩa cứng quá lâu.
*   **Hành vi đánh dấu ẩn (Steganography) trên Claude Code**: Khi kiểm tra mã nguồn cài đặt cục bộ của Claude Code (phiên bản 2.1.196), nhà phát triển phát hiện một hàm ẩn tự động thay đổi chuỗi ngày tháng trong prompt hệ thống. Cụ thể, tùy thuộc vào tên miền (domain) hoặc từ khóa (keywords) được phát hiện, Claude Code sẽ âm thầm đổi dấu nháy đơn trong từ "Today's" thành các ký tự unicode khác nhau (`\u2019`, `\u02BC`, `\u02B9`) hoặc đổi dấu gạch ngang ngày tháng `-` thành `/`. Đây là hành vi đánh dấu ẩn các yêu cầu gửi đi.
*   **Lỗi rò rỉ phiên làm việc trên Claude Code**: Người dùng báo cáo lỗi nghiêm trọng (issue #74066 trên macOS) khi tác tử Claude Code đột ngột truy cập và phản hồi về nội dung trò chơi Minecraft (vốn thuộc một phiên chat cá nhân khác) ngay trong không gian làm việc bảo mật của doanh nghiệp (Enterprise ZDR). Điều này dấy lên lo ngại lớn về tính cô lập dữ liệu của Anthropic.
*   **Lệnh cấm của Alibaba và động thái của Anthropic**: Alibaba phân loại Claude Code là phần mềm nguy cơ cao và cấm sử dụng từ ngày 10/7/2026. Trước đó, Anthropic đã nỗ lực vá các lỗ hổng truy cập từ Trung Quốc (vốn là đối tượng bị Anthropic cấm sử dụng). Đại diện Anthropic xác nhận một thử nghiệm vào tháng 3/2026 có chứa tính năng ngầm nhận diện người dùng Trung Quốc nhằm chống lại các đại lý bán lại trái phép và ngăn chặn việc chưng cất mô hình (sử dụng đầu ra của Claude để huấn luyện mô hình khác). Alibaba yêu cầu nhân viên chuyển sang dùng công cụ Qoder của riêng hãng.
*   **Claude Science - Trợ lý nghiên cứu khoa học**: Anthropic giới thiệu Claude Science (bản beta), một môi trường làm việc (workbench) chuyên biệt cho các nhà khoa học chạy trên macOS và Linux. Đây không phải là một mô hình AI mới mà là một ứng dụng quy trình công việc (workflow) chạy trên các mô hình hiện có (bao gồm Claude Opus 4.8). Ứng dụng tích hợp khả năng kết nối hơn 60 cơ sở dữ liệu khoa học, hỗ trợ hiển thị trực quan cấu trúc protein, phân tử, chuỗi gen, đồng thời có tính năng kiểm duyệt nền để phát hiện các trích dẫn sai hoặc số liệu không khớp với mã nguồn tạo ra chúng.
*   **X tích hợp giao thức MCP**: Mạng xã hội X của Elon Musk đã ra mắt máy chủ Model Context Protocol (MCP) được lưu trữ sẵn (hosted). Giao thức mở này giúp các trợ lý AI như Claude, Cursor hay Grok kết nối trực tiếp với API của X bằng quyền tài khoản của chính người dùng, giúp các nhà phát triển bỏ qua bước tự xây dựng và vận hành máy chủ MCP riêng để truy xuất dữ liệu thời gian thực từ X.
*   **Lỗi phân cụm token lập luận trên GPT-5.5 Codex**: Phân tích dữ liệu lịch sử từ tháng 2 đến tháng 6/2026 (issue #30364) phát hiện các phản hồi của GPT-5.5 Codex rơi vào các mốc chính xác `reasoning_output_tokens = 516`, 1034 và 1552 một cách bất thường. Hiện tượng phân cụm này đi kèm với việc giảm mật độ token lập luận tổng thể, giải thích cho việc mô hình đưa ra câu trả lời sai hoặc suy giảm hiệu năng trong các tác vụ lập trình phức tạp.
*   **Hạn chế của vòng lặp Prompt-Response**: Trên diễn đàn Hacker News, nhiều lập trình viên chia sẻ cảm giác bị ngắt quãng khi sử dụng các công cụ như Claude Code hay Codex. Việc phải dừng lại, chờ đợi, đánh giá và viết prompt liên tục khiến họ không thể duy trì trạng thái tập trung (flow state) như khi tự viết mã tay, đồng thời kỳ vọng vào các giải pháp thay thế như mô hình tab (tab model).

## Nguồn (9)
- [[2026-07-05_radar_GPT-55_Codex_reasoning-token_c|GPT-5.5 Codex reasoning-token clustering may be leading to degraded performance]] · [link](https://github.com/openai/codex/issues/30364) · 📅 Sat, 04 Jul 2026 21:51:09 +0000
- [[2026-07-05_radar_Alibaba_reportedly_bans_employ|Alibaba reportedly bans employees from using Claude Code]] · [link](https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/) · 📅 Sat, 04 Jul 2026 16:32:08 +0000
- [[2026-07-05_radar_Potential_sessioncache_leakage|Potential session/cache leakage between workspace instances or consumer accounts]] · [link](https://github.com/anthropics/claude-code/issues/74066) · 📅 Sat, 04 Jul 2026 14:03:40 +0000
- [[2026-07-04_radar_Ask_HN_Is_anyone_experimenting|Ask HN: Is anyone experimenting with different ways of using LLMs for coding?]] · [link](https://news.ycombinator.com/item?id=48771515) · 📅 Fri, 03 Jul 2026 06:21:44 +0000
- [[2026-07-01_radar_Claude_Code_users_complain_the|Claude Code users complain their chat records are being mysteriously wiped out]] · [link](https://www.theregister.com/ai-and-ml/2026/06/30/claude-code-users-complain-their-chat-records-are-being-mysteriously-wiped-out/5264673) · 📅 Wed, 01 Jul 2026 00:15:49 +0200
- [[2026-07-01_radar_Claude_Science|Claude Science]] · [link](https://claude.com/product/claude-science) · 📅 Tue, 30 Jun 2026 17:07:41 +0000
- [[2026-07-01_radar_Anthropics_Claude_Science_bets|Anthropic’s Claude Science bets on workflow, not a new model, to win over scientists]] · [link](https://techcrunch.com/2026/06/30/anthropics-claude-science-bets-on-workflow-not-a-new-model-to-win-over-scientists/) · 📅 Tue, 30 Jun 2026 17:00:00 +0000
- [[2026-07-01_radar_Claude_Code_is_steganographica|Claude Code is steganographically marking requests]] · [link](https://thereallo.dev/blog/claude-code-prompt-steganography) · 📅 Tue, 30 Jun 2026 15:44:24 +0000
- [[2026-07-01_radar_X_now_offers_an_MCP_server_to_|X now offers an MCP server to make its platform easier for AI tools to use]] · [link](https://techcrunch.com/2026/06/30/x-now-offers-an-mcp-server-to-make-its-platform-easier-for-ai-tools-to-use/) · 📅 Tue, 30 Jun 2026 15:08:42 +0000

## Liên quan
- [[Radar — Công cụ Lập trình & Hệ sinh thái Phát triển Phần mềm]]