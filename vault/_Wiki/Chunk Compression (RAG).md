---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật hậu xử lý nén các đoạn văn được truy xuất để tối ưu hóa ngữ cảnh và giảm chi phí tính toán cho LLM."
aliases: []
---

# Chunk Compression (RAG)

Chunk Compression (RAG) là một kỹ thuật hậu xử lý (post-retrieval) trong [[Advanced RAG]] nhằm giảm kích thước của các đoạn văn (chunks) được truy xuất trước khi chúng được đưa vào [[Large Language Model]] (LLM).

**Mục đích:**
*   **Giảm [[Context Bottleneck]]**: Các LLM có giới hạn về độ dài ngữ cảnh (context window). Nén chunks giúp đưa nhiều thông tin liên quan hơn vào cửa sổ ngữ cảnh mà không vượt quá giới hạn.
*   **Giảm chi phí tính toán**: Ngữ cảnh ngắn hơn đòi hỏi ít tài nguyên tính toán hơn cho quá trình tạo sinh.
*   **Tăng hiệu quả**: Loại bỏ các token dư thừa giúp LLM tập trung vào thông tin cốt lõi, có thể cải thiện chất lượng câu trả lời.

**Cách thức hoạt động:**
Sau khi các chunks được truy xuất và có thể đã được [[Re-ranking (RAG)]], một mô hình nén sẽ được áp dụng để loại bỏ các phần không cần thiết. Một ví dụ điển hình là sử dụng [[LLMLingua]], một kỹ thuật nén ngữ cảnh hiệu quả. Các phương pháp nén có thể bao gồm:
*   **Loại bỏ các câu/đoạn văn không liên quan**: Xác định và loại bỏ các phần của chunk không trực tiếp liên quan đến truy vấn.
*   **Tóm tắt**: Tạo ra một bản tóm tắt ngắn gọn của chunk.
*   **Loại bỏ từ dừng (stopwords) hoặc từ ít thông tin**: Giảm số lượng token mà không làm mất đi ý nghĩa cốt lõi.

Chunk Compression (RAG) là một chiến lược quan trọng để tối ưu hóa việc sử dụng cửa sổ ngữ cảnh của LLM, đặc biệt khi làm việc với các tài liệu dài hoặc khi cần đưa nhiều nguồn thông tin vào một truy vấn duy nhất.

## Liên quan
- [[Amortized Compression]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[RAG-MCP]]
- [[Self-RAG]]
- [[Modular RAG]]
- [[Query Decomposition (RAG)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Small-to-Big Retrieval]]
- [[Query Rewriting (RAG)]]