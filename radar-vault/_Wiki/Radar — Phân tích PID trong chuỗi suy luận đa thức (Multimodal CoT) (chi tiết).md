---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Phân tích PID trong chuỗi suy luận đa thức (Multimodal CoT) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phân tích PID trong chuỗi suy luận đa thức (Multimodal CoT)]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Dù các mô hình MLLM thể hiện năng lực suy luận mạnh mẽ, mối quan hệ giữa quá trình tính toán nội bộ và [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] phát ra bên ngoài vẫn chưa rõ ràng. Khung [[Radar — Phân tích PID trong chuỗi suy luận đa thức (Multimodal CoT)|PID]] mở rộng phép phân rã thông tin từ đầu ra cuối cùng sang từng bước phát sinh token (step-wise generation). Nghiên cứu giúp phát hiện liệu mô hình có thực sự "nhìn" vào hình ảnh để suy luận hay chỉ đang tự bịa ra lý do bằng văn bản dựa trên dữ liệu dư thừa. Phân tích tiến trình biến đổi thông tin qua từng bước giúp hiểu rõ cách MLLM tích hợp và chuyển đổi dữ liệu từ các phương thức cảm quan khác nhau.

---

## Nguồn (1)
- [[2026-12-15_radar_Who_Said_What_Decomposing_Moda|Who Said What? Decomposing Modality Information in Multimodal Chain of Thought]] · [link](https://arxiv.org/abs/2612.17452) · 📅 Mon, 14 Dec 2026 00:00:00 -0500