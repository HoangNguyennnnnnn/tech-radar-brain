---
source_count: 2
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
summary: Tác vụ QA yêu cầu tích hợp thông tin từ nhiều nguồn tài liệu khác nhau để
  trả lời các câu hỏi phức tạp đòi hỏi tìm kiếm đường dẫn kiến thức.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Multi-hop QA"]
---

# Multi-hop Question Answering (QA)

Multi-hop Question Answering (QA) là một loại tác vụ Question Answering đòi hỏi việc tích hợp thông tin từ nhiều đoạn văn bản hoặc tài liệu riêng biệt để đưa ra câu trả lời.

**Thách thức:**
*   Các hệ thống [[Retrieval Augmented Generation|RAG]] hiện tại thường gặp khó khăn với Multi-hop Question Answering (QA) vì chúng có xu hướng mã hóa các đoạn văn bản một cách độc lập. Điều này khiến việc kết nối thông tin giữa các nguồn khác nhau trở nên kém hiệu quả.
*   Để giải quyết các tác vụ như vậy, các hệ thống [[RAG truyền thống]] thường phải sử dụng nhiều bước truy xuất và tạo sinh [[Large Language Model|LLM]] lặp đi lặp lại (ví dụ: [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]) để ghép nối các đoạn văn bản rời rạc. Tuy nhiên, ngay cả khi được thực hiện hoàn hảo, phương pháp này vẫn thường không đủ cho nhiều kịch bản [[Knowledge Integration (AI)]] phức tạp, đặc biệt là các câu hỏi "path-finding [[Thuật toán — Multi-hop & Bandit|multi-hop]] questions" yêu cầu tìm kiếm đường dẫn trong mạng lưới kiến thức.

**Giải pháp của [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
[[Hippocampus (HippoRAG)|HippoRAG]] được thiết kế đặc biệt để giải quyết các thách thức của Multi-hop Question Answering (QA) bằng cách:
*   Sử dụng [[Knowledge Graph|Knowledge Graph (KG)]] làm chỉ mục bộ nhớ dài hạn, cho phép lưu trữ các liên kết và hiệp hội giữa các đơn vị kiến thức.
*   Áp dụng thuật toán [[Personalized PageRank (PPR)]] để khám phá các đường dẫn trong [[Knowledge Graph|KG]] và thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] trong một bước truy xuất duy nhất. Điều này giúp HippoRAG tích hợp thông tin hiệu quả hơn nhiều.

**Đánh giá:**
HippoRAG đã chứng minh hiệu suất vượt trội trên các benchmark Multi-hop Question Answering (QA) phổ biến như [[MuSiQue (Benchmark)]], [[2WikiMultiHopQA (Benchmark)]] và [[HotpotQA (Benchmark)]].

Xem thêm: [[Thuật toán — Multi-hop & Bandit|Multi-hop]] & Bandit

## Liên quan
- [[Multi-modal Search]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[RepLiQA]]
- [[Modular RAG]]
- [[Global Queries]]
- [[Multimodal AI]]
- [[Cache-Augmented Generation (CAG)]]
- [[GraphRAG]]

## Cập nhật [2026-07-24]

Multi-hop Question Answering (QA) là một loại tác vụ Hỏi đáp (QA) trong đó để trả lời một câu hỏi, hệ thống cần phải tổng hợp thông tin từ nhiều đoạn văn bản hoặc nhiều nguồn dữ liệu khác nhau, thường là thông qua một chuỗi các bước suy luận hoặc liên kết. Thay vì tìm kiếm một câu trả lời trực tiếp trong một đoạn văn bản duy nhất, hệ thống phải "nhảy" qua nhiều thông tin để xây dựng câu trả lời cuối cùng.

**Ví dụ:**
*   Câu hỏi: "Ai là đạo diễn của bộ phim mà diễn viên chính đã từng đoạt giải Oscar cho phim 'Parasite'?"
    *   Bước 1: Tìm diễn viên chính của 'Parasite' (Song Kang-ho).
    *   Bước 2: Tìm các bộ phim khác của Song Kang-ho.
    *   Bước 3: Tìm đạo diễn của bộ phim đó.

**Thách thức:**
*   **[[Context Bottleneck]]**: Các [[Large Language Model]] (LLM) có giới hạn về độ dài ngữ cảnh, khiến việc xử lý nhiều đoạn văn bản cùng lúc trở nên khó khăn.
*   **[[Lost in the Middle Problem]]**: LLM có thể bỏ qua thông tin quan trọng nếu nó nằm ở giữa một ngữ cảnh dài.
*   **Liên kết thông tin**: Yêu cầu khả năng suy luận và kết nối các mảnh thông tin rời rạc.

**Giải pháp:**
*   **[[Query Decomposition (RAG)]]**: Chia câu hỏi phức tạp thành các câu hỏi con đơn giản hơn.
*   **[[Chain-of-Thought]] (CoT)**: Hướng dẫn LLM suy luận từng bước.
*   **[[IRCoT (Iterative Retrieval with Chain-of-Thought)]]**: Kết hợp truy xuất lặp lại với suy luận CoT.
*   **[[GraphRAG]]**: Sử dụng [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs) để biểu diễn mối quan hệ giữa các thực thể, giúp dễ dàng duyệt qua các liên kết và tổng hợp thông tin từ nhiều "hop". [[GraphRAG]] đặc biệt hiệu quả trong việc giải quyết các Multi-hop Question Answering (QA) bằng cách tận dụng cấu trúc đồ thị và [[Hybrid Retrieval (GraphRAG)]].
*   **[[Agentic RAG]]**: Các [[AI Agent]] có thể lập kế hoạch và thực hiện các bước [[Information retrieval|truy xuất thông tin]] cần thiết để trả lời câu hỏi [[Thuật toán — Multi-hop & Bandit|đa bước]].

**Benchmarks:**
*   [[HotpotQA (Benchmark)]]
*   [[MuSiQue (Benchmark)]]
*   [[2WikiMultiHopQA (Benchmark)]]