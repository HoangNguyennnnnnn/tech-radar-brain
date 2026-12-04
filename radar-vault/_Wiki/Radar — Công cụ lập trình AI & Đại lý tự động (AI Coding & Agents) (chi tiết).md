---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-07-09'
---

# Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)]] · 7 nguồn · 🗓 2026-07-07

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, tích hợp đầy đủ thông tin cũ và mới theo đúng các nguyên tắc yêu cầu:

*   **8090 Labs gọi vốn thành công**: Chamath Palihapitiya, nhà sáng lập quỹ đầu tư Social Capital và là người dẫn chương trình podcast All-In, đã huy động được 135 triệu USD cho startup 8090 Labs do ông sáng lập vào tháng 1/2024. Vòng gọi vốn Series A này do Salesforce Ventures dẫn đầu, cùng sự tham gia của các nhà đầu tư nổi tiếng như WndrCo (Jeffrey Katzenberg), Craft Ventures ([[Radar — Cạnh tranh Mô hình ngôn ngữ lớn & Định tuyến AI|David Sacks]]), David Friedberg, Jason Calacanis, Nikesh Arora (CEO Palo Alto Networks) và Adam D’Angelo (CEO Quora). Sản phẩm cốt lõi của công ty là "Software Factory", một đại lý lập trình AI (AI coding agent) được thiết kế riêng cho các đội ngũ lập trình doanh nghiệp, cam kết tạo ra phần mềm chất lượng cao thay vì chỉ là các bản thử nghiệm sơ sài, đi kèm các tính năng kiểm soát cần thiết như nhật ký kiểm toán (audit trails). Palihapitiya cũng chính thức đảm nhận vai trò CEO toàn thời gian của startup này.
*   **Mô hình mã nguồn mở Ornith-1.0**: Dự án `deepreinforce-ai` đã công bố bộ mô hình mã nguồn mở tự cải thiện "Ornith-1.0" chuyên dụng cho tác vụ lập trình đại lý. Bộ mô hình này có các phiên bản 9B-Dense, 31B-Dense, 35B-MoE và 397B-MoE (được tinh chỉnh sau đào tạo trên nền tảng Gemma 4 và Qwen 3.5). Ornith-1.0 sử dụng phương pháp [[Học tăng cường]] (RL) để tối ưu hóa đồng thời cả giải pháp lẫn khung sườn (scaffold) dẫn dắt giải pháp, giúp đạt hiệu suất vượt trội trên các bài kiểm tra SWE-Bench, Terminal-Bench 2.1, NL2Repo và OpenClaw dưới giấy phép MIT.
*   **Cursor Mobile**: Cursor ra mắt ứng dụng di động "Cursor Mobile" cho phép người dùng đưa ra câu lệnh (prompt) trực tiếp cho các đại lý lập trình từ điện thoại. Ứng dụng này liên kết chặt chẽ với những thay đổi trong phiên bản Cursor 2.0 ra mắt vào tháng 10 trước đó, hướng tới việc chuyển dịch từ viết mã thủ công sang giám sát các đại lý viết mã độc lập. Xu hướng này phản ánh sự thay đổi lớn trong giới phát triển phần mềm, khi nhiều lập trình viên chuyển từ bàn làm việc nhiều màn hình sang sử dụng điện thoại để duy trì hội thoại liên tục với các đại lý từ xa.
*   **Quản trị đại lý tự động trong doanh nghiệp**: Khi các đại lý AI vượt ra ngoài giao diện trò chuyện thông thường để tự động kiểm tra mã nguồn, chạy thử nghiệm, đọc tài liệu, truy vấn cơ sở kiến thức và vận hành hệ thống nội bộ trong nhiều giờ liền, chúng mang lại năng suất cao nhưng cũng đi kèm rủi ro bảo mật lớn. Doanh nghiệp cần thiết lập một môi trường quản trị an toàn để kiểm soát quyền truy cập của các đại lý này đối với dữ liệu nhạy cảm và các hành động thực thi trên hệ thống [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]].
*   **[[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] và kỷ nguyên [[AI Agent]]**: CEO [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]], ông Guillermo Rauch, cho biết nền tảng [[Radar — Hạ tầng đám mây, Trung tâm dữ liệu và Thách thức về năng lượng, bảo mật|hạ tầng đám mây]] của công ty hiện xử lý 6 triệu lượt triển khai mỗi ngày, với 50% trong số đó được kích hoạt bởi các tác nhân lập trình ([[Radar — Kinh tế học và Kỹ thuật Sinh Mã nguồn với AI Agent|coding agents]]). Hơn 1 nghìn tỷ token chạy qua cổng AI ([[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI|AI gateway]]) của [[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] mỗi ngày. Ông Rauch nhận định hai "ứng dụng sát thủ" (killer apps) hiện tại của [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|AI Agent]] là các tác nhân lập trình và các tác nhân hỗ trợ nội bộ doanh nghiệp.
*   **OfficeCLI dành cho [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|AI Agent]]**: Dự án mã nguồn mở OfficeCLI (iOfficeAI) đã thu hút hơn 8.700 ngôi sao trên GitHub. Đây là bộ công cụ văn phòng đầu tiên được thiết kế riêng cho AI Agent, cho phép các tác nhân này đọc và chỉnh sửa trực tiếp các tệp Word (.docx), Excel (.xlsx) và PowerPoint (.pptx) chỉ với một dòng code. Công cụ này hoạt động độc lập dưới dạng một file nhị phân duy nhất (single binary), không yêu cầu cài đặt Microsoft Office hay các thư viện phụ thuộc, tích hợp sẵn công cụ kết xuất HTML độ trung thực cao để cung cấp "thị giác" cho AI.
*   **Lỗi rò rỉ phiên làm việc trên Claude Code**: Người dùng đã báo cáo một lỗi bảo mật nghiêm trọng (mã lỗi #74066) trên kho lưu trữ mã nguồn của Claude Code trên macOS. Lỗi này khiến dữ liệu bộ nhớ đệm hoặc phiên làm việc (session) bị rò rỉ giữa các tài khoản doanh nghiệp (Enterprise ZDR) và tài khoản cá nhân, dẫn đến việc [[AI Agent]] tự động thực hiện hoặc nhắc lại các tác vụ của người dùng khác (ví dụ như yêu cầu xây dựng đền thờ Minecraft).

## Nguồn (7)
- [[2026-07-07_radar_Vercel_CEO_Guillermo_Rauch_on_|Vercel CEO Guillermo Rauch on the fight to split off models from agents]] · [link](https://techcrunch.com/2026/07/06/vercel-ceo-guillermo-rauch-on-the-fight-to-split-off-models-from-agents/) · 📅 Mon, 06 Jul 2026 19:49:10 +0000
- [[2026-07-07_radar_OfficeCLI_Office_suite_for_AI_|OfficeCLI: Office suite for AI agents to read and edit Microsoft Office files]] · [link](https://github.com/iOfficeAI/OfficeCLI) · 📅 Mon, 06 Jul 2026 16:47:44 +0000
- [[2026-07-05_radar_Potential_sessioncache_leakage|Potential session/cache leakage between workspace instances or consumer accounts]] · [link](https://github.com/anthropics/claude-code/issues/74066) · 📅 Sat, 04 Jul 2026 14:03:40 +0000
- [[2026-06-30_radar_Chamath_Palihapitiya_raises_13|Chamath Palihapitiya raises $135M Series A for his AI coding startup, takes CEO role]] · [link](https://techcrunch.com/2026/06/29/chamath-palihapitiya-raises-135m-series-a-for-his-ai-coding-startup-takes-ceo-role/) · 📅 Mon, 29 Jun 2026 20:55:50 +0000
- [[2026-06-30_radar_Ornith-10_self-improving_open-|Ornith-1.0: self-improving open-source models for agentic coding]] · [link](https://github.com/deepreinforce-ai/Ornith-1) · 📅 Mon, 29 Jun 2026 17:16:17 +0000
- [[2026-06-30_radar_Cursor_now_has_a_mobile_app_fo|Cursor now has a mobile app for guiding your coding agent on the go]] · [link](https://techcrunch.com/2026/06/29/cursor-now-has-a-mobile-app-for-guiding-your-coding-agent-on-the-go/) · 📅 Mon, 29 Jun 2026 17:03:50 +0000
- [[2026-06-30_radar_How_to_Govern_Autonomous_Agent|How to Govern Autonomous Agents in Enterprise AI Factories]] · [link](https://developer.nvidia.com/blog/how-to-govern-autonomous-agents-in-enterprise-ai-factories/feed/) · 📅 2026-06-29T15:50:28Z

## Liên quan
- [[Radar — Kỷ nguyên AI Agent & Ứng dụng di động tự trị]]