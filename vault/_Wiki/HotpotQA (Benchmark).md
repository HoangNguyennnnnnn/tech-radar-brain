---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# HotpotQA (Benchmark)

HotpotQA (Benchmark) là một bộ dữ liệu Question Answering được thiết kế để kiểm tra khả năng suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop reasoning) và giải thích (explainability) của các mô hình.

**Đặc điểm:**
*   Mặc dù cũng là một benchmark [[Multi-hop Question Answering (QA)]], HotpotQA (Benchmark) thường được coi là "ít thách thức hơn" so với các bộ dữ liệu như [[MuSiQue (Benchmark)]] và [[2WikiMultiHopQA (Benchmark)]].
*   Nó yêu cầu mô hình tìm kiếm và kết hợp thông tin từ nhiều đoạn văn bản để trả lời câu hỏi, đồng thời xác định các đoạn văn bản hỗ trợ câu trả lời.

**Kết quả với [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
*   [[HippoRAG]] cũng đã được đánh giá trên HotpotQA (Benchmark).
*   Mặc dù các cải tiến có thể không lớn bằng trên các bộ dữ liệu khó hơn, [[HippoRAG]] vẫn đạt được những cải tiến, đặc biệt khi được tích hợp với [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]. Điều này cho thấy tính linh hoạt và khả năng bổ sung của [[HippoRAG]] với các phương pháp hiện có.

## Liên quan
- [[GraphRAG]]
- [[RepLiQA]]