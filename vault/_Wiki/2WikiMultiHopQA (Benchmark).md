---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# 2WikiMultiHopQA (Benchmark)

2WikiMultiHopQA (Benchmark) là một bộ dữ liệu benchmark phổ biến khác được sử dụng để đánh giá hiệu suất của các hệ thống Question Answering, đặc biệt tập trung vào [[Multi-hop Question Answering (QA)]].

**Đặc điểm:**
*   Tương tự như [[MuSiQue (Benchmark)]], 2WikiMultiHopQA (Benchmark) đòi hỏi các mô hình phải tổng hợp thông tin từ nhiều đoạn văn bản để trả lời các câu hỏi.
*   Đây là một trong những benchmark chính mà [[HippoRAG]] được đánh giá.

**Kết quả với [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
*   [[HippoRAG]] đã thể hiện sự cải thiện hiệu suất vượt trội (lên đến 20 điểm) so với các phương pháp [[Retrieval Augmented Generation|RAG]] hiện tại trên bộ dữ liệu 2WikiMultiHopQA (Benchmark), cho thấy khả năng mạnh mẽ của nó trong việc xử lý các tác vụ [[Multi-hop Question Answering (QA)]] phức tạp.

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Knowledge Graph]]
- [[Wiki Compiler]]
- [[RepLiQA]]
- [[GraphRAG]]
- [[Personalized PageRank (PPR)]]