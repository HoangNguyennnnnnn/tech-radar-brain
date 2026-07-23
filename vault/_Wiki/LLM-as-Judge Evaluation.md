---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# LLM-as-Judge Evaluation

[[LLM-as-Judge Evaluation]] là một phương pháp đánh giá văn bản được tạo ra bởi [[Large Language Model]] bằng cách sử dụng một LLM khác làm trọng tài (judge). Phương pháp này đã trở nên phổ biến như một giải pháp thay thế có thể mở rộng cho đánh giá của con người (human evaluation).

**Cơ chế:**
Một LLM (ví dụ: Claude Sonnet được sử dụng trong nghiên cứu [[WiCER]]) được cung cấp các tiêu chí chấm điểm có cấu trúc (structured scoring rubrics) và được yêu cầu đánh giá chất lượng, độ chính xác, tính liên quan, v.v., của câu trả lời do một LLM khác tạo ra.

**Ưu điểm:**
*   **Khả năng mở rộng (Scalability):** Có thể đánh giá một lượng lớn câu trả lời nhanh chóng và tự động, vượt xa khả năng của đánh giá thủ công.
*   **Hiệu quả chi phí (Cost-effectiveness):** Giảm sự phụ thuộc vào đánh giá của con người, vốn tốn kém và tốn thời gian.
*   **Tính nhất quán:** Một LLM judge có thể áp dụng các tiêu chí đánh giá một cách nhất quán hơn so với nhiều người đánh giá khác nhau.

**Xác thực:**
Trong nghiên cứu về [[WiCER]], phương pháp [[LLM-as-Judge Evaluation]] được xác thực bằng một đánh giá của con người trên một mẫu nhỏ (100 mẫu) để đảm bảo tính công bằng và độ tin cậy của kết quả đánh giá. Điều này giúp củng cố niềm tin vào các điểm số chất lượng được tạo ra bởi LLM judge.

**Liên quan:** [[WiCER]], [[Large Language Model]], [[Fact Pinning]].

## Liên quan
- [[Self-verification (LLM)]]
- [[LM vs LM]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Retrieval Augmented Generation]]
- [[LLM Serving]]