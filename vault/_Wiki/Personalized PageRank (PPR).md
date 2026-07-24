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

# Personalized PageRank (PPR)

Personalized PageRank (PPR) là một thuật toán được sử dụng trong [[HippoRAG]] để thực hiện truy xuất thông tin trực tuyến (online retrieval) và suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop reasoning) trên [[Knowledge Graph|Knowledge Graph (KG)]]. Đây là một biến thể của thuật toán [[PageRank]] truyền thống.

**Cách hoạt động:**
Không giống như [[PageRank]] chuẩn phân phối xác suất trên toàn bộ đồ thị, Personalized PageRank (PPR) chỉ phân phối xác suất thông qua một tập hợp các nút nguồn (source nodes) do người dùng định nghĩa, còn gọi là "hạt giống" (seeds). Điều này cho phép thuật toán ưu tiên các nút và đường dẫn liên quan đến các hạt giống cụ thể.

**Ứng dụng trong [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
Trong [[HippoRAG]], Personalized PageRank (PPR) đóng vai trò quan trọng trong việc mô phỏng chức năng [[Pattern Completion (Memory)]] của [[Hippocampus (HippoRAG)]]:
*   **Xác định hạt giống:** Khi có một truy vấn mới, [[Large Language Model|LLM]] của [[HippoRAG]] trích xuất các thực thể được đặt tên (named entities) nổi bật từ truy vấn. Các thực thể này sau đó được liên kết với các nút trong [[Knowledge Graph|KG]] và trở thành các "query nodes" (nút truy vấn), đóng vai trò là các hạt giống cho Personalized PageRank (PPR).
*   **Khám phá đồ thị:** Thuật toán Personalized PageRank (PPR) chạy trên [[Knowledge Graph|KG]] từ các query nodes này, khám phá các đường dẫn trong đồ thị và xác định các biểu đồ con (subgraphs) có liên quan.
*   **Suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]]:** Quá trình này cho phép [[HippoRAG]] thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop reasoning) trong một bước truy xuất duy nhất, bằng cách tích hợp thông tin từ nhiều đoạn văn bản khác nhau thông qua các liên kết trong [[Knowledge Graph|KG]].
*   **Hiệu quả:** Việc sử dụng Personalized PageRank (PPR) giúp [[HippoRAG]] đạt được hiệu suất cao trong [[Multi-hop Question Answering (QA)]] một cách nhanh chóng và tiết kiệm chi phí.

Personalized PageRank (PPR) là một kỹ thuật cốt lõi cho phép [[HippoRAG]] vượt qua những hạn chế của các phương pháp [[Retrieval Augmented Generation|RAG]] truyền thống trong việc tích hợp kiến thức.

Xem thêm: [[Thuật toán — Graph Boost (PPR)]]

## Liên quan
- [[2WikiMultiHopQA (Benchmark)]]
- [[Open Information Extraction (OpenIE)]]
- [[GraphRAG]]