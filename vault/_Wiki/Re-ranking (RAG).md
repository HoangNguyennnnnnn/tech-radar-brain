---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-09-18'
summary: "Kỹ thuật hậu xử lý giúp sắp xếp lại các tài liệu đã truy xuất để ưu tiên thông tin liên quan nhất trước khi đưa vào LLM."
aliases: []
---

# Re-ranking (RAG)

Re-ranking (RAG) là một kỹ thuật hậu xử lý (post-retrieval) quan trọng trong [[Advanced RAG]] nhằm cải thiện chất lượng của các tài liệu được truy xuất trước khi chúng được đưa vào [[Large Language Model]] (LLM) để tạo sinh.

**Mục đích:**
*   Sắp xếp lại thứ tự các kết quả truy xuất ban đầu để ưu tiên các tài liệu có liên quan cao nhất đến truy vấn.
*   Loại bỏ các tài liệu nhiễu hoặc kém liên quan đã lọt qua bước truy xuất ban đầu.
*   Tối ưu hóa ngữ cảnh đầu vào cho LLM, giúp LLM tập trung vào thông tin quan trọng nhất.

**Cách thức hoạt động:**
Sau khi bước truy xuất ban đầu (ví dụ, dựa trên [[Cosine similarity]]) trả về một tập hợp các đoạn văn (chunks), một mô hình [[Re-ranking]] chuyên biệt sẽ được sử dụng. Mô hình này thường là một mô hình [[Transformer (deep learning)]] nhỏ hơn, được huấn luyện để đánh giá mức độ liên quan giữa truy vấn và từng tài liệu được truy xuất. Nó sẽ gán một điểm số mới cho mỗi tài liệu, sau đó các tài liệu sẽ được sắp xếp lại theo điểm số này. Chỉ top-k tài liệu được xếp hạng cao nhất mới được chuyển tiếp đến LLM.

**Lợi ích:**
*   Cải thiện độ chính xác và liên quan của ngữ cảnh đầu vào cho LLM.
*   Giảm thiểu tác động của "retrieval noise" (nhiễu truy xuất).
*   Giúp LLM tạo ra câu trả lời chất lượng cao hơn và ít bị [[Hallucination (LLM)]] hơn.

Re-ranking (RAG) là một bước thiết yếu để tinh chỉnh kết quả từ các bộ truy xuất ban đầu, đặc biệt khi các bộ truy xuất đó có thể trả về nhiều tài liệu không hoàn toàn phù hợp.

## Liên quan
- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[Retrieval Augmented Generation]]
- [[Named entity recognition]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Self-RAG]]
- [[Modular RAG]]
- [[Naive RAG]]
- [[FLARE]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[GraphRAG]]
- [[Small-to-Big Retrieval]]
- [[Query Decomposition (RAG)]]
- [[Corrective RAG]]
- [[Retrieval Augmented Generation]]
- [[Query Expansion (RAG)]]