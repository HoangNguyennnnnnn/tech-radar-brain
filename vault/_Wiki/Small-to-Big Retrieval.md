---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật RAG truy xuất các đoạn văn nhỏ để xác định độ liên quan, sau đó cung cấp ngữ cảnh lớn hơn cho LLM để đảm bảo câu trả lời đầy đủ."
aliases: []
---

# Small-to-Big Retrieval

Small-to-Big Retrieval là một kỹ thuật hậu xử lý (post-retrieval) trong [[Advanced RAG]] được thiết kế để cung cấp ngữ cảnh tối ưu cho [[Large Language Model]] (LLM) bằng cách kết hợp lợi ích của việc truy xuất chính xác với việc cung cấp thông tin đầy đủ.

**Cách thức hoạt động:**
1.  **Truy xuất ban đầu (Small chunks)**: Hệ thống ban đầu truy xuất các đoạn văn (chunks) có kích thước nhỏ hơn. Các chunks nhỏ này thường tập trung vào các thông tin cụ thể và giúp xác định nhanh chóng các phần tài liệu có liên quan nhất đến truy vấn.
2.  **Xác định liên quan**: Dựa trên các chunks nhỏ được truy xuất, hệ thống đánh giá mức độ liên quan của chúng với truy vấn.
3.  **Cung cấp ngữ cảnh lớn hơn (Big chunks)**: Khi một chunk nhỏ được xác định là liên quan, hệ thống sẽ truy xuất và cung cấp toàn bộ đoạn văn lớn hơn hoặc tài liệu gốc chứa chunk nhỏ đó cho giai đoạn tạo sinh của LLM. Điều này đảm bảo rằng LLM nhận được đầy đủ ngữ cảnh cần thiết để tạo ra câu trả lời toàn diện và chính xác, tránh việc bị "mất thông tin" do chỉ nhận các đoạn quá ngắn.

**Ưu điểm:**
*   **Độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]]**: Các chunks nhỏ giúp bộ truy xuất tập trung và chính xác hơn trong việc tìm kiếm các điểm khớp.
*   **Ngữ cảnh đầy đủ**: Cung cấp các chunks lớn hơn cho LLM đảm bảo rằng không có thông tin quan trọng nào bị bỏ lỡ, giúp LLM có cái nhìn toàn diện hơn.
*   **Hiệu quả**: Kết hợp tốc độ của truy xuất nhỏ với sự đầy đủ của ngữ cảnh lớn.

Small-to-Big Retrieval là một chiến lược hiệu quả để cân bằng giữa việc tìm kiếm thông tin chính xác và việc cung cấp ngữ cảnh phong phú cho [[Retrieval Augmented Generation]].

## Liên quan
- [[Semantic Search]]
- [[Information retrieval]]
- [[GraphRAG]]
- [[Modular RAG]]
- [[Self-RAG]]
- [[Re-ranking (RAG)]]
- [[Query Rewriting (RAG)]]
- [[Chunk Compression (RAG)]]