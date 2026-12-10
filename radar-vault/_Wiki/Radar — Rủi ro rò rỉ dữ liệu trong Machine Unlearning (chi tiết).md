---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-10
status: draft
source_count: 1
---

# Rủi ro rò rỉ dữ liệu trong Machine Unlearning — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning]] · 1 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Việc xóa tri thức khỏi mô hình ngôn ngữ (Machine Unlearning) hiện nay thường dựa trên tối ưu hóa tổn thất quên trung bình. Nhóm nghiên cứu chỉ ra rằng trên bộ dữ liệu TOFU và bí mật doanh nghiệp giả định, các kỹ thuật hiện hành vẫn để lộ thông tin khi người dùng thực hiện stochastic decoding. Khung RSU ra đời nhằm giải quyết vấn đề này bằng cách thiết lập ngân sách rủi ro cho từng mục dữ liệu cụ thể. RSU kết hợp biến đổi unlikelihood primal, dập tắt tăng tốc kép (bounded damped dual ascent) và các đại diện rủi ro đa khoảng (multi-span risk proxies). Kết quả thử nghiệm trên LUME Task 2 cho thấy RSU đạt điểm tổng hợp 0,972, vượt baseline không tham chiếu mạnh nhất 22,7 điểm phần trăm và bảo toàn 98,9–100% dữ liệu không thuộc mục tiêu xóa.

---

## Nguồn (1)
- [[2026-12-10_radar_Average_Forgetting_Hides_Indiv|Average Forgetting Hides Individual Leaks: Risk-Sensitive Constrained Unlearning for Language Models]] · [link](https://arxiv.org/abs/2612.14254) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
