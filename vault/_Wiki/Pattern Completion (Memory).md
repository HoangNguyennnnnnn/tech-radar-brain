---
type: concept
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
summary: Khả năng truy xuất bộ nhớ hoàn chỉnh từ một tín hiệu một phần, được HippoRAG
  mô phỏng bằng thuật toán Personalized PageRank trên đồ thị tri thức.
tags:
- type/concept
updated: '2026-10-03'
aliases: []
---

# Pattern Completion (Memory)

Pattern Completion (Memory) là một trong hai mục tiêu chính của [[Long-Term Memory (AI)|bộ nhớ dài hạn]] ở người, theo [[Hippocampal Memory Indexing Theory]].

**Khái niệm:**
*   Pattern Completion (Memory) là khả năng truy xuất một bộ nhớ hoàn chỉnh từ một tín hiệu hoặc kích thích một phần. Ví dụ, nhìn thấy một khuôn mặt quen thuộc có thể gợi lại toàn bộ ký ức về một người hoặc một sự kiện.
*   Trong bộ não con người, chức năng này được thúc đẩy bởi Hippocampus, nơi tận dụng hệ thống bộ nhớ phụ thuộc ngữ cảnh của nó (đặc biệt là vùng CA3) để xác định và truy xuất các bộ nhớ liên quan từ chỉ mục vùng hải mã.

**Trong [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
[[Hippocampus (HippoRAG)|HippoRAG]] mô phỏng Pattern Completion (Memory) trong giai đoạn truy xuất trực tuyến (online retrieval):
*   Khi [[Hippocampus (HippoRAG)]] (là [[Knowledge Graph|Knowledge Graph (KG)]]) nhận được các tín hiệu một phần (query nodes) từ truy vấn, nó sẽ thực hiện hoàn thành mẫu.
*   HippoRAG sử dụng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Personalized PageRank (PPR)]] trên [[Knowledge Graph|KG]], với các query nodes làm hạt giống. [[Personalized PageRank (PPR)]] khám phá các đường dẫn trong đồ thị, kích hoạt các "vùng lân cận" liên quan và xác định các biểu đồ con chứa thông tin hoàn chỉnh cần thiết để trả lời truy vấn.
*   Quá trình này cho phép HippoRAG thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] ([[Thuật toán — Multi-hop & Bandit|multi-hop]] reasoning) và tích hợp thông tin từ nhiều nguồn khác nhau để tạo ra câu trả lời đầy đủ, ngay cả khi truy vấn ban đầu chỉ cung cấp các manh mối rời rạc.

Pattern Completion (Memory) là một chức năng thiết yếu giúp HippoRAG vượt trội trong các tác vụ [[Multi-hop Question Answering (QA)]] và [[Knowledge Integration (AI)]].

## Liên quan
- [[Forgetting curve]]
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]
- [[Neocortex (HippoRAG)]]
- [[Pattern Separation (Memory)]]