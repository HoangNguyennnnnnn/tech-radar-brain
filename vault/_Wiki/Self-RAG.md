---
source_count: 2
sources: ["2026-06-21_SOTA_RAG_Variants_Overview"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Self-RAG là biến thể RAG cho phép LLM tự chủ truy xuất và đánh giá thông tin thông qua các reflection tokens đặc biệt để tăng độ chính xác."
aliases: ["Self-Reflective Retrieval Augmented Generation"]
---

**Self-RAG** (Self-Reflective [[Retrieval Augmented Generation]]) là một biến thể chuyên biệt SOTA trong hệ sinh thái [[Bản đồ — Các biến thể RAG SOTA]] (và [[Retrieval Augmented Generation]]), cho phép [[Large Language Model|LLM]] tự chủ hơn trong việc quyết định khi nào cần [[Information retrieval|truy xuất thông tin]] và cách sử dụng thông tin đó. Thay vì luôn truy xuất một cách thụ động, Self-RAG huấn luyện LLM tạo ra các **special reflection tokens** để tự điều phối và đánh giá toàn bộ quy trình retrieval.

## Cách thức hoạt động
Self-RAG huấn luyện LLM để tạo ra các reflection tokens đặc biệt cùng với các token văn bản thông thường:
- `[Retrieve]`: LLM tạo ra token này khi nhận thấy cần phải truy xuất thông tin để trả lời truy vấn (truy xuất có điều kiện).
- `[IsREL]`: Đánh giá xem đoạn văn (passage) được truy xuất có liên quan đến truy vấn hay không.
- `[IsSUP]`: Đánh giá xem câu trả lời đang được tạo ra có được hỗ trợ bởi đoạn văn đó hay không.
- `[IsUSE]`: Đánh giá xem câu trả lời có hữu ích cho việc giải quyết truy vấn cuối cùng hay không.

Quá trình huấn luyện bao gồm fine-tuning LLM trên một tập dữ liệu được chú thích với các token này. Dựa trên các token được tạo ra, hệ thống thực hiện:
1. Kích hoạt truy xuất khi `[Retrieve]` xuất hiện.
2. Lọc bỏ các đoạn văn không liên quan hoặc không hỗ trợ dựa trên `[IsREL]` và `[IsSUP]`.
3. Điều chỉnh chiến lược tạo sinh và chọn câu trả lời tối ưu nhất dựa trên điểm số hữu ích `[IsUSE]`.

## Ưu nhược điểm
- **Ưu điểm**: 
  - Truy xuất có điều kiện giúp tránh lãng phí tài nguyên, giảm latency và giảm nhiễu (noise).
  - Không retrieve khi không cần thiết.
  - Nâng cao khả năng tự chủ, tự đánh giá chất lượng thông tin và khả năng suy luận của LLM trong quy trình RAG.
  - Cải thiện độ chính xác và chất lượng câu trả lời cuối cùng.
- **Nhược điểm**: Cần phải fine-tuning LLM (không phải là giải pháp plug-and-play dùng ngay với các mô hình API đóng).

## Vị trí trong kiến trúc
Thuộc nhóm các biến thể chuyên biệt SOTA, là bước tiến trong các kiến trúc RAG, phối hợp chặt chẽ cùng các kỹ thuật như [[FLARE]], [[Corrective RAG]] (CRAG), và [[Graph RAG]].

## Liên quan
- [[Multimodal RAG]]
- [[Re-ranking (RAG)]]
- [[RAG truyền thống]]
- [[Advanced RAG]]
- [[FLARE]]
- [[Corrective RAG]]
- [[Graph RAG]]
- [[Agentic RAG]]
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]
- [[Bản đồ — Các biến thể RAG SOTA]]

## Bổ sung định lượng từ nguồn

## Links
- https://alphaxiv.org/abs/2407.21059 ([[Modular RAG]])
- https://alphaxiv.org/abs/2501.09136 ([[Agentic RAG]])
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 ([[Stable-RAG]])
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])

## Tổng quan
Self-RAG là phương pháp huấn luyện các [[Large Language Model]] tự sinh ra các token phản chiếu ([[Reflection Tokens (Self-RAG)]]) bao gồm Retrieve, IsREL, IsSUP, và IsUSE để kiểm soát chất lượng sinh nội dung và truy hồi thông tin.

Tham khảo thêm: [[FLARE]], [[Corrective RAG]], [[Generation-time correction (LLM)]].

---