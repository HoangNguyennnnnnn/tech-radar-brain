---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Qwen3.5-2B
- Medical Sycophancy
- LLM Evaluation
- Token Budget
- Grading Bias
- Medical QA
- LLM Grader
- Fine-Tuning
- Cancer-Myth
updated: '2026-12-27'
status: draft
source_count: 2
---

# Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế

> ⚠️ Vấn đề · 2 nguồn · 🗓 🔄 Cập nhật 2026-12-27

## Vấn đề

- Chất lượng và hiệu quả tinh chỉnh (fine-tuning) của mô hình y tế Qwen3.5-2B bị biến động mạnh tùy thuộc vào mô hình LLM được chọn làm giám khảo (grader) hơn là bản thân bộ tiêu chí chấm điểm (rubric). · 🗓 2026-12-27
- Toàn bộ kết quả chấm điểm hiện tại hoàn toàn phụ thuộc vào LLM tự động và chưa từng được kiểm chứng hay đánh giá bởi các bác sĩ/chuyên gia con người. · 🗓 2026-12-27

## Điểm chính

- Việc thay đổi mô hình chấm điểm tạo ra sự khác biệt lớn hơn nhiều so với việc thay đổi tiêu chí đánh giá câu trả lời y tế.
- Lợi ích của việc fine-tuning tăng lên dưới đánh giá của một giám khảo nhưng lại bị sụt giảm khi đánh giá bởi hai giám khảo khác.
- Việc loại bỏ các câu hỏi thuộc tập huấn luyện làm giảm hiệu ứng tích cực của tinh chỉnh.
- Sau khi fine-tuning, các mô hình chấm điểm ghi nhận ít lỗi sửa vô lý đối với các niềm tin đúng và ít lỗi sửa tiền đề sai trên tập dữ liệu Cancer-Myth.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế (chi tiết)|Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế — chi tiết]]

## Nguồn (2)
- [[2026-12-26_radar_Study_finds_Qwen35-2Bs_medical|Study finds Qwen3.5-2B’s medical answers vary widely by grader and token limit]] · [link](https://digestai.news/story/study-finds-qwen3-5-2bs-medical-answers-vary-widely-by-grader-and-toke?utm_source=rss) · 📅 Fri, 25 Dec 2026 05:00:00 GMT
- [[2026-12-27_radar_Who_Grades_the_Answer_Judge_Ch|Who Grades the Answer? Judge Choice and Token Budgets in Medical Sycophancy Evaluation]] · [link](https://arxiv.org/abs/2612.39972) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tác động của kỹ thuật xoay đáp án (Option Rotation) trong VLM y tế]]