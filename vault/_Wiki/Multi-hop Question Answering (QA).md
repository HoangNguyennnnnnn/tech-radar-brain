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

# Multi-hop Question Answering (QA)

[[Multi-hop Question Answering (QA)]] là một loại tác vụ Question Answering đòi hỏi việc tích hợp thông tin từ nhiều đoạn văn bản hoặc tài liệu riêng biệt để đưa ra câu trả lời.

**Thách thức:**
*   Các hệ thống [[Retrieval Augmented Generation|RAG]] hiện tại thường gặp khó khăn với [[Multi-hop Question Answering (QA)]] vì chúng có xu hướng mã hóa các đoạn văn bản một cách độc lập. Điều này khiến việc kết nối thông tin giữa các nguồn khác nhau trở nên kém hiệu quả.
*   Để giải quyết các tác vụ như vậy, các hệ thống RAG truyền thống thường phải sử dụng nhiều bước truy xuất và tạo sinh [[Large Language Model|LLM]] lặp đi lặp lại (ví dụ: [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]) để ghép nối các đoạn văn bản rời rạc. Tuy nhiên, ngay cả khi được thực hiện hoàn hảo, phương pháp này vẫn thường không đủ cho nhiều kịch bản [[Knowledge Integration (AI)]] phức tạp, đặc biệt là các câu hỏi "path-finding multi-hop questions" yêu cầu tìm kiếm đường dẫn trong mạng lưới kiến thức.

**Giải pháp của HippoRAG:**
[[HippoRAG]] được thiết kế đặc biệt để giải quyết các thách thức của [[Multi-hop Question Answering (QA)]] bằng cách:
*   Sử dụng [[Knowledge Graph|Knowledge Graph (KG)]] làm chỉ mục bộ nhớ dài hạn, cho phép lưu trữ các liên kết và hiệp hội giữa các đơn vị kiến thức.
*   Áp dụng thuật toán [[Personalized PageRank (PPR)]] để khám phá các đường dẫn trong [[Knowledge Graph|KG]] và thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] trong một bước truy xuất duy nhất. Điều này giúp [[HippoRAG]] tích hợp thông tin hiệu quả hơn nhiều.

**Đánh giá:**
[[HippoRAG]] đã chứng minh hiệu suất vượt trội trên các benchmark [[Multi-hop Question Answering (QA)]] phổ biến như [[MuSiQue (Benchmark)]], [[2WikiMultiHopQA (Benchmark)]] và [[HotpotQA (Benchmark)]].

Xem thêm: Multi-hop & Bandit

## Liên quan
- [[Multimodal AI]]
- [[Cache-Augmented Generation (CAG)]]
- [[GraphRAG]]