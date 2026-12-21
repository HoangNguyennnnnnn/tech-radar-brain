---
type: note
aliases:
- Sepsis-3
- Clinical AI
- Agent Code Defects
- State Validity
- Safety Probing
- Romanized Hindi
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-21'
---

# Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-05

## Vấn đề

- Sự biến thiên trong cách cài đặt định nghĩa Sepsis-3 làm mô hình AI dự đoán lâm sàng giảm tới 18 điểm AUROC và 13 điểm F1 so với nhãn của chuyên gia. · 🗓 2026-12-05
- Mã nguồn do AI agent tạo ra vượt qua 100% các bài kiểm tra ẩn (hidden tests) nhưng vẫn chứa lỗi biểu diễn và duy trì trạng thái, dẫn đến tính toán sai trên dữ liệu thực tế. · 🗓 2026-12-05
- Các kỹ thuật dò biểu diễn nội bộ (internal state probing) kiểm toán an toàn AI thất bại trước các phép kiểm tra đối chứng cơ bản và không đáng tin cậy trên ngôn ngữ phi Anh ngữ (Romanized Hindi). · 🗓 2026-12-05

## Điểm chính

- Định nghĩa Sepsis-3 không đồng nhất giữa các nghiên cứu khiến kết quả AI lâm sàng khó so sánh và suy giảm độ chính xác thực tế.
- 15/15 chương trình do agent viết vượt qua toàn bộhidden testsuite của 7 bài toán tối ưu nhưng đều mắc lỗi sai logic khi chạy trên dữ liệu đầu vào hợp lệ khác.
- Đánh giá [[An toàn AI]] bằng phương pháp probe nội bộ trên mô hình Qwen3-8B tiếng Hindi viết chữ Latinh đưa ra kết quả giả do probe kích hoạt tương tự trên cả yêu cầu vô hại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI (chi tiết)|Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI — chi tiết]]

## Nguồn (3)
- [[2026-12-05_radar_Implementation_Variability_Mak|Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data]] · [link](https://arxiv.org/abs/2612.05538) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Diagnosing_State_Validity_in_A|Diagnosing State Validity in Agent-Generated Code]] · [link](https://arxiv.org/abs/2612.05893) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Beyond_Refusal_Auditing_Intern|Beyond Refusal: Auditing Internal Representations After Safety Fine-Tuning in Romanized Hindi]] · [link](https://arxiv.org/abs/2612.05012) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiểm toán tự động và giám sát an toàn hệ thống AI]]
- [[Radar — Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế]]