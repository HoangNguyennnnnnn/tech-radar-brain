---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Data Redaction
- LLM Agent Traces
- Privacy Protection
- Microsoft Presidio
updated: '2026-12-22'
status: draft
source_count: 1
---

# Bảo mật và ẩn danh dữ liệu trong nhật ký hoạt động của Agent AI

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- Nghiên cứu đo lường mức độ mất mát thông tin chẩn đoán lỗi khi thực hiện ẩn danh (redaction) nhật ký vết (traces) của LLM Agent.
- Việc dùng ký hiệu giữ chỗ theo định dạng loại (`<PHONE>`) làm ẩn 94-100% lỗi định danh đối với các mô hình đánh giá và che mất các dấu vết nhận diện.
- Giải pháp "Derived Tokens" giúp duy trì liên kết giữa các mảnh định danh (ví dụ: "4 số cuối điện thoại 5349") với giá trị gốc, khôi phục khả năng phát hiện lỗi lên 27/79 trường hợp.
- Phương pháp này đòi hỏi công cụ phát hiện (detector) đạt độ phủ (recall) từ 85% trở lên; nếu dùng Microsoft Presidio thực tế, chỉ số cải thiện chỉ đạt 2,5 điểm do Presidio bỏ sót 56% vết chứa định danh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật và ẩn danh dữ liệu trong nhật ký hoạt động của Agent AI (chi tiết)|Bảo mật và ẩn danh dữ liệu trong nhật ký hoạt động của Agent AI — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_When_Redaction_Breaks_Debuggin|When Redaction Breaks Debugging: Measuring and Mitigating Diagnostic Information Loss in LLM Agent Traces]] · [link](https://arxiv.org/abs/2612.23685) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung ẩn danh NER bảo vệ riêng tư và kiểm soát định kiến trong tuyển dụng AI]]
- [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức]]
- [[Radar — Nghiên cứu lý thuyết về quyền riêng tư dữ liệu, xử lý tài liệu và tổng hợp]]
- [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá]]