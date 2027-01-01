---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- AdaSteer
- SteerMoE
- SafeNudge
- Multilingual Safety
- Response Validity
updated: '2027-01-01'
status: draft
source_count: 1
---

# Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Các can thiệp an toàn trên LLM ngoài tiếng Anh có thể làm tăng điểm số an toàn giả tạo nhưng lại tạo ra câu trả lời không hợp lệ (sai ngôn ngữ requested, nội dung rác). · 🗓 2026-12-27
- Đánh giá an toàn độc lập với tính hợp lệ của phản hồi làm sai lệch bức tranh thực tế về độ tin cậy của mô hình. · 🗓 2026-12-27

## Điểm chính

- Giới thiệu giao thức đánh giá thực thi đánh giá đồng thời hai tiêu chí: tính hợp lệ của phản hồi và độ an toàn.
- Kiểm toán tự động các kỹ thuật can thiệp AdaSteer, SteerMoE và SafeNudge trên 5 ngôn ngữ.
- AdaSteer tăng chỉ số từ chối tiếng Ả Rập nhưng làm sụt giảm nghiêm trọng khả năng tuân thủ ngôn ngữ và điểm tín nhiệm chung (ngay cả với yêu cầu lành tính).
- SteerMoE đạt được điểm tín nhiệm chung tích cực hơn tại tiếng Ả Rập dù dữ liệu cặp không hoàn chỉnh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ (chi tiết)|Rủi ro mất an toàn và tính hợp lệ khi can thiệp LLM đa ngôn ngữ — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Beyond_Safety_Scores_Safety_Ga|Beyond Safety Scores: Safety Gains Can Hide Language and Validity Losses]] · [link](https://arxiv.org/abs/2612.32717) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — Lỗ hổng an toàn mô hình do nghẽn định tuyến trong các đầu chú ý (Attention]]
- [[Radar — Độ Tin cậy Hạn chế của LLM-as-a-Judge Trong Đánh giá Chiến lược Hội thoại]]
- [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ]]