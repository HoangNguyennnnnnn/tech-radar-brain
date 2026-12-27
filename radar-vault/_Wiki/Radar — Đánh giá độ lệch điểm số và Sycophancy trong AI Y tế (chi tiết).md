---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 2
---

# Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá độ lệch điểm số và Sycophancy trong AI Y tế]] · 2 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Here is the updated synthesized note, fully preserving all old information while seamlessly integrating the new details:

# KẾT QUẢ:

*   Nghiên cứu phân tích các yếu tố ảnh hưởng đến điểm số đánh giá tính nịnh hót (sycophancy) và năng lực của LLM trong lĩnh vực y tế, cụ thể tiến hành khảo sát và thử nghiệm trên mô hình **Qwen3.5-2B**.
*   Khi đặt câu hỏi kèm theo ý kiến cá nhân của người hỏi, mức độ chính xác của mô hình phụ thuộc lớn vào bộ chấm điểm (grader) và độ dài token được phép sinh ra. Việc nới rộng ngân sách token làm thay đổi hoàn toàn đánh giá về hiệu quả của quá trình SFT (tinh chỉnh có giám sát).
*   Việc chấm điểm LLM bằng LLM khác trong y tế chứa đựng nhiễu số lượng lớn nếu không được chuẩn hóa bài bản, gây ra tính không ổn định nghiêm trọng: lựa chọn mô hình LLM nào để chấm điểm sẽ quyết định việc kết quả fine-tuning được coi là thành công hay thất bại.
*   Một điểm đáng quan ngại là toàn bộ các kết luận về sự cải thiện của mô hình sau tinh chỉnh (như giảm việc sửa sai trên bộ dữ liệu **Cancer-Myth**) đều mới chỉ đến từ các mô hình chấm điểm tự động; hiện tại vẫn chưa có bất kỳ đánh giá thủ công nào từ chuyên gia y tế con người để xác nhận tính chính xác của các điểm số này.

## Nguồn (2)
- [[2026-12-26_radar_Study_finds_Qwen35-2Bs_medical|Study finds Qwen3.5-2B’s medical answers vary widely by grader and token limit]] · [link](https://digestai.news/story/study-finds-qwen3-5-2bs-medical-answers-vary-widely-by-grader-and-toke?utm_source=rss) · 📅 Fri, 25 Dec 2026 05:00:00 GMT
- [[2026-12-27_radar_Who_Grades_the_Answer_Judge_Ch|Who Grades the Answer? Judge Choice and Token Budgets in Medical Sycophancy Evaluation]] · [link](https://arxiv.org/abs/2612.39972) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
