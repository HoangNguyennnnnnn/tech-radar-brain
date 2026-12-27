---
type: note
aliases:
- Machine Unlearning
- Risk-Sensitive Unlearning
- RSU
- Privacy Leakage
- SmoothMax
- CVaR
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-27'
---

# Rủi ro rò rỉ dữ liệu trong Machine Unlearning

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-10

## Vấn đề

- Các mô hình ngôn ngữ sau khi áp dụng thuật toán [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|unlearning]] trung bình (như NPO, GradDiff) vẫn làm rò rỉ dữ liệu nhạy cảm hoặc bí mật doanh nghiệp khi bị truy vấn bằng kỹ thuật giải mã ngẫu nhiên (stochastic decoding). · 🗓 2026-12-10
- Mức tổn thất quên trung bình (average forget loss) tạo ra cảm giác an toàn giả tạo vì không kiểm soát được rủi ro rò rỉ trên từng mục dữ liệu riêng lẻ. · 🗓 2026-12-10

## Điểm chính

- Nghiên cứu chứng minh mô hình đạt điểm quên trung bình tốt vẫn có thể tiết lộ dữ liệu gốc dưới cơ chế giải mã ngẫu nhiên.
- Đề xuất khung RSU (Risk-Sensitive Unlearning) tối ưu hóa việc duy trì tri thức đồng thời giới hạn ngân sách rủi ro rò rỉ dữ liệu.
- RSU sử dụng các đại diện rủi ro SmoothMax hoặc Conditional Value-at-Risk (CVaR) để kiểm soát các trường hợp rò rỉ nghiêm trọng nhất.
- Kiểm thử trên Llama-3.2-1B-Instruct và [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|OLMo]]-1B-0724 cho thấy RSU-CVaR đạt 0 mục rò rỉ dư thừa trên tập TOFU forget10.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning (chi tiết)|Rủi ro rò rỉ dữ liệu trong Machine Unlearning — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Average_Forgetting_Hides_Indiv|Average Forgetting Hides Individual Leaks: Risk-Sensitive Constrained Unlearning for Language Models]] · [link](https://arxiv.org/abs/2612.14254) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro An toàn, Học Ngầm và Lỗi Tối ưu hóa Căn chỉnh trong Mô hình Ngôn ngữ Lớn]]
- [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức]]
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ]]
- [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá]]