---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Phương pháp truy xuất lặp lại kết hợp Chain-of-Thought để giải quyết các
  tác vụ Multi-hop Question Answering trong hệ thống RAG.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# IRCoT (Iterative Retrieval with Chain-of-Thought)

IRCoT (Iterative Retrieval with Chain-of-Thought) là một phương pháp truy xuất lặp lại (iterative retrieval) được sử dụng trong các hệ thống [[Retrieval Augmented Generation|RAG]] để giải quyết các tác vụ [[Multi-hop Question Answering (QA)]].

**Cách hoạt động:**
*   IRCoT sử dụng nhiều bước truy xuất và tạo sinh [[Large Language Model|LLM]] một cách lặp đi lặp lại.
*   Mỗi bước, [[Large Language Model|LLM]] có thể tạo ra một phần của câu trả lời hoặc một truy vấn con mới, sau đó được sử dụng để truy xuất thêm thông tin.
*   Quá trình này tiếp tục cho đến khi đủ thông tin được thu thập để trả lời câu hỏi ban đầu, cho phép ghép nối các đoạn văn bản rời rạc.
*   Tên gọi "[[Chain-of-Thought]]" ngụ ý rằng phương pháp này thường kết hợp với kỹ thuật [[Chain-of-Thought]] để hướng dẫn [[Large Language Model|LLM]] suy luận từng bước.

**So sánh với [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
*   IRCoT là một trong những phương pháp [[Retrieval Augmented Generation|RAG]] tiên tiến được sử dụng làm đường cơ sở (baseline) để so sánh với [[Hippocampus (HippoRAG)|HippoRAG]].
*   Mặc dù IRCoT có thể giải quyết các tác vụ [[Thuật toán — Multi-hop & Bandit|đa bước]], nó thường tốn kém hơn (10-20 lần) và chậm hơn (6-13 lần) so với phương pháp truy xuất một bước của HippoRAG.
*   HippoRAG đạt được hiệu suất tương đương hoặc tốt hơn IRCoT trong khi hiệu quả hơn đáng kể.
*   Thú vị hơn, HippoRAG có thể được kết hợp với IRCoT để mang lại những cải tiến đáng kể hơn nữa, cho thấy chúng có thể bổ sung cho nhau.

## Liên quan
- [[Information retrieval]]
- [[Agentic RAG]]
- [[Knowledge Integration (AI)]]
- [[GraphRAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]