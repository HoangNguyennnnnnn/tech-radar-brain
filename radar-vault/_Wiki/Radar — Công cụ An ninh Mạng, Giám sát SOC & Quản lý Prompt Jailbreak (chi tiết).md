---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-02'
---

# Công cụ An ninh Mạng, Giám sát SOC & Quản lý Prompt Jailbreak — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ An ninh Mạng, Giám sát SOC & Quản lý Prompt Jailbreak]] · 3 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Ứng dụng AI trong an ninh mạng chuyên sâu và nghiên cứu các lỗ hổng an toàn prompt:
- **Claude-BugHunter**: Tệp kỹ năng biến Claude Code thành công cụ hỗ trợ tấn công thử nghiệm (red-team). Tích hợp 681 mẫu báo cáo lỗ hổng thực tế được phân loại theo 24 lớp lỗ hổng mã nguồn/web, kết nối trực tiếp với Burp Suite qua MCP server.
- **AiSOC**: Hệ thống SOC tự động hóa chuẩn hóa dữ liệu đo kiểm (telemetry), chạy 2.538 quy tắc phát hiện sự cố, nhóm các cảnh báo và sử dụng LLM agent cục bộ để điều tra. Mọi thao tác và công cụ agent sử dụng đều được ghi lại trong sổ nhật ký suy luận (decision ledger) để con người phê duyệt trước khi hành động.
- **Tài nguyên Jailbreaks**: Bộ sưu tập các câu lệnh System Prompt, Persona Lock, Modelfile Ollama của nhiều dòng mô hình (GLM, DeepSeek, Kimi, Qwen, Claude, Gemini, Grok). Dự án phục vụ mục đích nghiên cứu cách đè lệnh (instruction hierarchy) và nâng cao khả năng phòng vệ trước các cuộc tấn công [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt Injection]].

---

## Nguồn (3)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)

## Liên quan
- [[Radar — An Ninh AI, Bảo Mật Mạng & Tuân Thủ Xuất Bản Ứng Dụng]]