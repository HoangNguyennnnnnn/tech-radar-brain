---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Self-RAG

**Self-RAG** là một biến thể tiên tiến của [[Retrieval Augmented Generation]] (RAG) cho phép [[Large Language Model|LLM]] tự chủ hơn trong việc quyết định khi nào cần truy xuất thông tin và cách sử dụng thông tin đó. Thay vì luôn truy xuất một cách thụ động, Self-RAG huấn luyện LLM tạo ra các **special reflection tokens** (hoặc [[Reflection Tokens (Self-RAG)]]) để tự điều phối và đánh giá toàn bộ quy trình retrieval.

## Cách thức hoạt động
Self-RAG huấn luyện LLM để tạo ra các reflection tokens đặc biệt cùng với các token văn bản thông thường:
- `[Retrieve]`: LLM tạo ra token này khi nhận thấy cần phải truy xuất thông tin để trả lời truy vấn (truy xuất có điều kiện).
- `[IsREL]`: (Is Relevant) Đánh giá xem đoạn văn (passage) được truy xuất có liên quan đến truy vấn hay không.
- `[IsSUP]`: (Is Supporting) Đánh giá xem câu trả lời đang được tạo ra có được hỗ trợ bởi đoạn văn đó hay không.
- `[IsUSE]`: (Is Useful) Đánh giá xem câu trả lời có hữu ích cho việc giải quyết truy vấn cuối cùng hay không.

Quá trình huấn luyện bao gồm Fine-tuning LLM trên một tập dữ liệu được chú thích với các token này. Dựa trên các token được tạo ra, hệ thống thực hiện:
1. Kích hoạt truy xuất khi `[Retrieve]` xuất hiện.
2. Lọc bỏ các đoạn văn không liên quan hoặc không hỗ trợ dựa trên `[IsREL]` và `[IsSUP]`.
3. Điều chỉnh chiến lược tạo sinh và chọn câu trả lời tối ưu nhất dựa trên điểm số hữu ích `[IsUSE]`.

## Ưu nhược điểm
- **Ưu điểm**: 
  - Truy xuất có điều kiện giúp tránh lãng phí tài nguyên, giảm latency và giảm nhiễu (noise).
  - Nâng cao khả năng tự chủ, tự đánh giá chất lượng thông tin và khả năng suy luận của LLM trong quy trình RAG.
  - Cải thiện độ chính xác và chất lượng câu trả lời cuối cùng.
- **Nhược điểm**: Cần phải fine-tuning LLM (không phải là giải pháp plug-and-play dùng ngay với các API đóng).

## Vị trí trong kiến trúc
Thuộc **Looping Pattern** trong [[Modular RAG]] và là một ví dụ điển hình của [[Agentic RAG Taxonomy]] (hoặc [[Agentic RAG]]), nơi LLM đóng vai trò như một tác nhân tự chủ điều phối luồng thông tin.

## Liên quan
- [[Stable-RAG]]
- [[FLARE]]
- [[Corrective RAG]]
- [[Entity-Relation Extraction]]
- [[Self-verification (LLM)]]
- [[Query Expansion (RAG)]]
- [[Chunk Compression (RAG)]]
- [[Query Rewriting (RAG)]]
- [[Small-to-Big Retrieval]]
- [[Self-aligned optimization strategy]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

## Nguồn tham khảo
- arXiv 2407.21059 ([[Modular RAG]] survey)
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>