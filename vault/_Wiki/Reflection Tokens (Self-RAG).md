---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
summary: Các token đặc biệt trong kiến trúc Self-RAG giúp LLM tự đánh giá chất lượng
  truy xuất và điều chỉnh hành vi tạo sinh.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Reflection Tokens (Self-RAG)

Reflection Tokens (Self-RAG) là một khái niệm cốt lõi trong kiến trúc [[Self-RAG]], cho phép [[Large Language Model]] (LLM) tự đánh giá và điều chỉnh hành vi của mình trong quá trình tạo sinh và truy xuất.

**Mục đích:**
*   **Tự đánh giá**: LLM có khả năng tự đánh giá chất lượng của các đoạn văn được truy xuất và độ liên quan của chúng với truy vấn.
*   **Điều khiển truy xuất**: LLM có thể quyết định khi nào cần thực hiện [[Information retrieval|truy xuất thông tin]] và khi nào không cần.
*   **Cải thiện chất lượng tạo sinh**: Dựa trên đánh giá, LLM có thể điều chỉnh cách nó sử dụng thông tin được truy xuất để tạo ra câu trả lời tốt hơn.

**Các loại Reflection Tokens:**
Trong [[Self-RAG]], LLM được huấn luyện để tạo ra các token đặc biệt này:
*   `[Retrieve]`: Token này được tạo ra khi LLM nhận thấy cần phải truy xuất thông tin từ [[Knowledge base|cơ sở tri thức]] để trả lời truy vấn.
*   `[IsREL]`: (Is Relevant) Token này được tạo ra để đánh giá xem một đoạn văn được truy xuất có liên quan đến truy vấn hay không.
*   `[IsSUP]`: (Is Supporting) Token này đánh giá xem đoạn văn được truy xuất có hỗ trợ cho câu trả lời đang được tạo ra hay không.
*   `[IsUSE]`: (Is Useful) Token này đánh giá xem đoạn văn có hữu ích cho việc tạo ra câu trả lời cuối cùng hay không.

**Cách thức hoạt động:**
Trong quá trình Fine-tuning, LLM được huấn luyện để tạo ra các Reflection Tokens (Self-RAG) này cùng với các token văn bản thông thường. Dựa trên các token này, hệ thống có thể:
*   Kích hoạt quá trình truy xuất khi `[Retrieve]` được tạo ra.
*   Lọc bỏ các đoạn văn không liên quan hoặc không hỗ trợ dựa trên `[IsREL]`, `[IsSUP]`, `[IsUSE]`.
*   Điều chỉnh chiến lược tạo sinh của LLM dựa trên chất lượng của thông tin được truy xuất.

Việc sử dụng Reflection Tokens (Self-RAG) giúp [[Self-RAG]] trở thành một hệ thống RAG tự chủ và hiệu quả hơn, giảm thiểu việc truy xuất không cần thiết và cải thiện độ chính xác của câu trả lời.

## Liên quan
- [[GraphRAG]]
- [[FLARE]]
- [[Modular RAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Retrieval Augmented Generation]]
- [[Self-verification (LLM)]]