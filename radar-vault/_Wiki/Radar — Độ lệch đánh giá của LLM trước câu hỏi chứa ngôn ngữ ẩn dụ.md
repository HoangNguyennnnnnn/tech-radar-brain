---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Figurative Framing
- LLM Bias
- Decision Flip
- Judgment Shifts
- Model Fairness
updated: '2026-12-22'
status: draft
source_count: 1
---

# Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- LLM đưa ra các phán quyết khắt khe hơn đáng kể khi câu hỏi đầu vào được diễn đạt bằng ngôn ngữ ẩn dụ, cường điệu, so sánh hoặc mỉa mai, mặc dù nội dung kịch bản giữ nguyên. · 🗓 2026-12-22
- Các mô hình nguồn mở ghi nhận tỷ lệ đảo ngược phán quyết (flip rate) từ tích cực sang tiêu cực (hoặc ngược lại) lên tới 11.1%, cao hơn nhiều so với con người. · 🗓 2026-12-22
- Ngôn ngữ ẩn dụ làm chệch sự chú ý của mô hình khỏi kịch bản chính, dẫn đến sự thiếu ổn định trong các tác vụ quan trọng như chấm bài báo khoa học, duyệt hồ sơ xin việc và tư vấn đạo đức. · 🗓 2026-12-22

## Điểm chính

- Đánh giá 9 mô hình ngôn ngữ thuộc 6 dòng mô hình trên các kịch bản đạo đức, toán học, sự thật, phản biện bài báo và duyệt CV.
- GPT-5.6 Sol đánh giá khắt khe hơn 17.5% số lần khi gặp câu hỏi ẩn dụ (tương đương mức biến đổi ở người).
- Khác với con người (ít thay đổi bản chất quyết định), LLM dễ bị thay đổi hẳn kết luận phán quyết do ảnh hưởng từ cách diễn đạt từ ngữ.
- Phân tích cho thấy từ ngữ ẩn dụ làm xao nhãng cơ chế chú ý (attention) của mô hình khỏi các chi tiết cốt lõi của kịch bản.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ (chi tiết)|Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_LLMs_Judge_You_Harshly_When_Yo|LLMs Judge You Harshly When You Speak Figuratively]] · [link](https://arxiv.org/abs/2612.29571) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Sự suy giảm không đồng đều các năng lực ngôn ngữ khi lượng hóa LLM]]
- [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]