---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các khía cạnh an ninh mạng liên quan đến AI bao gồm ứng dụng AI để phòng vệ và nghiên cứu các lỗ hổng an toàn của chính mô hình AI:
- **Trung tâm An ninh AI (AiSOC)**: Hệ thống Security Operations Center mã nguồn mở, có khả năng tự host (self-hostable). AiSOC ingests và chuẩn hóa dữ liệu giám sát an ninh (dữ liệu viễn thám), nhóm các cảnh báo thành sự cố và chạy qua thư viện 7.023 quy tắc (2.538 quy tắc thực thi). Các [[AI Agent]] tiến hành điều tra sự cố theo khuôn mẫu [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|MITRE ATT&CK]], ghi lại toàn bộ prompt, [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] và lệnh gọi công cụ vào nhật ký quyết định (decision ledger) để con người duyệt trước khi đưa ra hành động ứng phó hoặc thực thi ngăn chặn.
- **Nghiên cứu [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt Injection]] & Vượt rào (Jailbreaking)**: Bộ sưu tập/repo `jailbreaks` tổng hợp chi tiết 32 mẫu system prompt, định nghĩa và định dạng khóa nhân cách (persona / persona locks), cấu hình tệp `AGENTS.md`, chính sách không gian làm việc và Modelfiles của Ollama tác động đến hơn 26 mô hình AI khác nhau. Danh sách bao gồm các dòng [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]] / [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] (GLM, [[Radar — Công cụ hỗ trợ lập trình, Kiểm thử & Bảo mật bằng AI|DeepSeek]], [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]]) lẫn mô hình đóng / closed frontier (Claude, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Grok). Tài liệu này phục vụ nghiên cứu an ninh mạng, giúp các nhà phát triển hiểu rõ cách thứ bậc chỉ thị (instruction hierarchy), xung đột prompt và việc override chính sách ảnh hưởng đến hành vi mô hình, từ đó nâng cao khả năng kháng bẫy [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]] cho hệ thống AI.
- **Kỹ thuật bảo vệ dữ liệu truyền tải (AIVPN)**: Dự án nghiên cứu khám phá phương pháp bảo vệ dữ liệu truyền tải trên mạng bằng cách kết hợp mã hóa đường ống UDP với các mặt nạ lưu lượng (traffic masks). Bằng cách giả lập các cấu trúc gói tin như STUN hoặc QUIC và sử dụng thẻ định danh ngẫu nhiên (resonance tag) tính toán ở thời gian O(1), AIVPN thử nghiệm khả năng ẩn giấu lưu lượng trước các hệ thống kiểm tra gói tin sâu (DPI) mà không làm rò rỉ ID phiên làm việc.
Khía cạnh an ninh mạng liên quan đến AI ghi nhận hai luồng phát triển chính: bảo vệ hệ thống hạ tầng và [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|nghiên cứu an toàn]] mô hình.
Dự án AiSOC xây dựng mô hình Trung tâm Vận hành An ninh mạng (Security Operations Center) tự host, mã nguồn mở. Hệ thống tiếp nhận dữ liệu telemetry từ các công cụ bảo mật, chạy thư viện luật để phát hiện mối đe dọa và chuyển cho các agent AI điều tra. Mọi bước tư duy, lệnh gọi công cụ của agent đều được ghi lại trong sổ nhật ký (decision ledger) cho phép con người kiểm tra và phê duyệt trước khi thi hành phản ứng. Hệ thống hỗ trợ máy chủ MCP kết nối với Claude, Cursor và Continue.
Ở mảng nghiên cứu an toàn prompt, dự án jailbreaks lưu trữ bộ sưu tập đầy đủ các câu lệnh hệ thống (system prompts), cấu hình quy tắc và kỹ thuật can thiệp prompt đối với 26+ mô hình bao gồm cả mô hình mã nguồn mở (GLM, DeepSeek, Qwen) và mô hình đóng (Claude, Gemini, Grok). Tài liệu này cung cấp dữ liệu phục vụ nghiên cứu sự ảnh hưởng của phân cấp lệnh (instruction hierarchies) và giúp các nhà phát triển xây dựng hệ thống kháng lại các đợt tấn công [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]].
---
Ứng dụng AI trong [[Radar — CloudCover huy động vốn Series A triển khai phòng thủ mạng viễn thông|an ninh mạng]] chuyên sâu và nghiên cứu các lỗ hổng an toàn prompt:
- **Claude-BugHunter**: Tệp kỹ năng biến Claude Code thành công cụ hỗ trợ tấn công thử nghiệm (red-team). Tích hợp 681 mẫu báo cáo lỗ hổng thực tế được phân loại theo 24 lớp lỗ hổng mã nguồn/web, kết nối trực tiếp với Burp Suite qua MCP server.
- **AiSOC**: Hệ thống SOC tự động hóa chuẩn hóa dữ liệu đo kiểm (telemetry), chạy 2.538 quy tắc phát hiện sự cố, nhóm các cảnh báo và sử dụng LLM agent cục bộ để điều tra. Mọi thao tác và công cụ agent sử dụng đều được ghi lại trong sổ nhật ký suy luận (decision ledger) để con người phê duyệt trước khi hành động.
- **Tài nguyên Jailbreaks**: Bộ sưu tập các câu lệnh System Prompt, Persona Lock, Modelfile Ollama của nhiều dòng mô hình (GLM, DeepSeek, Kimi, Qwen, Claude, Gemini, Grok). Dự án phục vụ mục đích nghiên cứu cách đè lệnh (instruction hierarchy) và nâng cao khả năng phòng vệ trước các cuộc tấn công [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt Injection]].

## Nguồn (4)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)