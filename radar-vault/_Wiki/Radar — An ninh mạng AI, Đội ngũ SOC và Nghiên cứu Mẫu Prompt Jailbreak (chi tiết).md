---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-11-25
---

# An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak]] · 2 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Các khía cạnh an ninh mạng liên quan đến AI bao gồm ứng dụng AI để phòng vệ và nghiên cứu các lỗ hổng an toàn của chính mô hình AI:
- **Trung tâm An ninh AI (AiSOC)**: Hệ thống tự host (self-hostable) ingests dữ liệu giám sát an ninh, chuẩn hóa và chạy qua thư viện 7.023 quy tắc (2.538 quy tắc thực thi). Các [[AI Agent]] tiến hành điều tra sự cố theo khuôn mẫu MITRE ATT&CK, ghi lại toàn bộ prompt và lệnh gọi công cụ để con người duyệt trước khi đưa ra hành động ứng phó.
- **Nghiên cứu [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt Injection]] & Vượt rào (Jailbreaking)**: Bộ sưu tập `jailbreaks` tổng hợp chi tiết các system prompt, định nghĩa persona, chính sách không gian làm việc và Modelfiles của Ollama nhằm nghiên cứu cách thứ bậc chỉ thị (instruction hierarchy) và xung đột prompt ảnh hưởng đến hành vi của các dòng mô hình mở (GLM, DeepSeek, Qwen) lẫn mô hình đóng (Claude, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]], Grok). Dự án hướng đến việc phục vụ nghiên cứu nâng cao khả năng kháng [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]] cho AI.

---

## Nguồn (2)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)