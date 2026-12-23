---
aliases:
- AiSOC
- Jailbreaks
- Prompt Injection
- MITRE ATT&CK
- OpenCode Zen
- AIVPN
- DPI Bypass
- System Prompts
- Claude-BugHunter
- Jailbreak Prompts
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-03
---

# An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak

> 📄 Thông tin · 4 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- AiSOC cung cấp trung tâm vận hành an ninh mạng (SOC) mã nguồn mở, tự động hóa quy trình điều tra sự cố bằng [[AI Agent]] với sổ nhật ký minh bạch (decision ledger).
- Bộ sưu tập Jailbreaks tổng hợp 32 cấu hình prompt, định dạng [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền|AGENTS.md]] và chính sách không gian làm việc dùng để nghiên cứu cơ chế phòng thủ [[Radar — Prompt injection và tấn công nhắm agent dùng tool|prompt injection]] cho các mô hình AI.
- AIVPN thử nghiệm phương pháp kết hợp mã hóa đường ống UDP và ngụy trang lưu lượng giao thức để chống kiểm tra gói tin sâu (DPI).
- Ứng dụng AI vào vận hành an ninh mạng (SOC) và nghiên cứu cấu trúc prompt/jailbreak cho các mô hình ngôn ngữ.
- [[Radar — Suy luận LLM Cục bộ, Bảo mật AI và Môi trường Sandbox|AiSOC]] là Trung tâm Vận hành [[Radar — CloudCover huy động vốn Series A triển khai phòng thủ mạng viễn thông|An ninh mạng]] AI mã nguồn mở, tự động chuẩn hóa dữ liệu cảnh báo, phân loại sự cố bằng agent AI và theo dõi theo khung MITRE ATT&CK.
- Dự án jailbreaks tổng hợp 32 system prompt, định nghĩa nhân vật ([[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|persona]] lock) và chính sách không gian làm việc của 26+ mô hình AI phục vụ mục đích [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|nghiên cứu an toàn]] AI.
- Claude-BugHunter cung cấp bộ 83 kỹ năng và 15 câu lệnh slash cho Claude Code phục vụ công tác red-team và săn lỗi nhận thưởng (bug hunting).
- AiSOC là Trung tâm Điều hành An ninh (SOC) mã nguồn mở tự host, tích hợp [[AI Agent]] để phân tích sự cố theo khuôn mẫu MITRE ATT&CK.
- Kho lưu trữ `jailbreaks` tổng hợp 32 prompt hệ thống và chính sách đè (policy overrides) áp dụng trên 26+ mô hình AI phục vụ [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|nghiên cứu an toàn]] AI.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak (chi tiết)|An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak — chi tiết]]

## Nguồn (4)
- [[2026-11-03_radar_beenuarAiSOC|beenuar/AiSOC]] · [link](https://github.com/beenuar/AiSOC)
- [[2026-11-01_radar_togg53192-cmdjailbreaks|togg53192-cmd/jailbreaks]] · [link](https://github.com/togg53192-cmd/jailbreaks)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)

## Liên quan
- [[Radar — An Ninh AI, Bảo Mật Mạng & Tuân Thủ Xuất Bản Ứng Dụng]]
- [[Radar — Tài nguyên học tập & Jailbreak]]
- [[Radar — An Ninh AI, Bảo Mật Mạng & Tuân Thủ Xuất Bản Ứng Dụng]]
- [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn]]
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]]