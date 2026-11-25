---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-11-25'
---

# Giải pháp an ninh mạng AI, trung tâm SOC tự động và nghiên cứu prompt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp an ninh mạng AI, trung tâm SOC tự động và nghiên cứu prompt]] · 2 nguồn · 🗓 2026-11-21

## Tổng hợp đầy đủ

Khía cạnh an ninh mạng liên quan đến AI ghi nhận hai luồng phát triển chính: bảo vệ hệ thống hạ tầng và [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|nghiên cứu an toàn]] mô hình.

Dự án AiSOC xây dựng mô hình Trung tâm Vận hành An ninh mạng (Security Operations Center) tự host, mã nguồn mở. Hệ thống tiếp nhận dữ liệu telemetry từ các công cụ bảo mật, chạy thư viện luật để phát hiện mối đe dọa và chuyển cho các agent AI điều tra. Mọi bước tư duy, lệnh gọi công cụ của agent đều được ghi lại trong sổ nhật ký (decision ledger) cho phép con người kiểm tra và phê duyệt trước khi thi hành phản ứng. Hệ thống hỗ trợ máy chủ MCP kết nối với Claude, Cursor và Continue.

Ở mảng nghiên cứu an toàn prompt, dự án jailbreaks lưu trữ bộ sưu tập đầy đủ các câu lệnh hệ thống (system prompts), cấu hình quy tắc và kỹ thuật can thiệp prompt đối với 26+ mô hình bao gồm cả mô hình mã nguồn mở (GLM, DeepSeek, Qwen) và mô hình đóng (Claude, Gemini, Grok). Tài liệu này cung cấp dữ liệu phục vụ nghiên cứu sự ảnh hưởng của phân cấp lệnh (instruction hierarchies) và giúp các nhà phát triển xây dựng hệ thống kháng lại các đợt tấn công [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]].

---

## Nguồn (2)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)

## Liên quan
- [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak]]