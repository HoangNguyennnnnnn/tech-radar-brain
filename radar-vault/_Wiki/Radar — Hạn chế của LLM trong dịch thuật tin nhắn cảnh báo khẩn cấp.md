---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Emergency Warnings
- Machine Translation
- CrisiText
- MQM Error Annotation
- LLM Reliability
updated: '2026-12-22'
status: draft
source_count: 1
---

# Hạn chế của LLM trong dịch thuật tin nhắn cảnh báo khẩn cấp

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- Dù đạt chất lượng dịch thuật tổng thể cao, LLM vẫn mắc sai sót đối với các thông tin cốt lõi mang tính sinh tử trong các cảnh báo khẩn cấp. · 🗓 2026-12-22
- Đánh giá dựa trên LLM (LLM-as-a-judge) chỉ đạt mức tương quan trung bình so với chuyên gia con người khi chấm điểm từng bản dịch sự cố cụ thể. · 🗓 2026-12-22

## Điểm chính

- Sử dụng khung MQM để gán nhãn thủ công các lỗi dịch thuật trên bộ dữ liệu tin nhắn khẩn cấp CrisiText.
- Mô hình ngôn ngữ dễ làm sai lệch các thông số quan trọng như địa điểm, hành động trú ẩn hoặc cấp độ nguy hiểm trong thông điệp khẩn cấp.
- Việc sử dụng LLM để tự đánh giá bản dịch khẩn cấp chưa đủ độ tin cậy để thay thế con người.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế của LLM trong dịch thuật tin nhắn cảnh báo khẩn cấp (chi tiết)|Hạn chế của LLM trong dịch thuật tin nhắn cảnh báo khẩn cấp — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_How_Well_Can_LLMs_Translate_Em|How Well Can LLMs Translate Emergency Warnings? An Evaluation of Translation Quality Using Human Error Annotations]] · [link](https://arxiv.org/abs/2612.30044) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Dịch thuật tài liệu y khoa cục bộ bằng LLM (chi tiết)]]
- [[Radar — Dịch thuật tài liệu y khoa cục bộ bằng LLM]]
- [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ]]