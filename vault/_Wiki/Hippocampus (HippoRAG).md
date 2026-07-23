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

# Hippocampus (HippoRAG)

Trong kiến trúc [[HippoRAG]], [[Hippocampus (HippoRAG)]] là một thành phần nhân tạo mô phỏng chức năng của Hippocampus trong [[Hippocampal Memory Indexing Theory]] của bộ não con người.

**Vai trò và Chức năng:**
*   **Chỉ mục vùng hải mã nhân tạo:** [[Hippocampus (HippoRAG)]] được hiện thực hóa bằng một [[Knowledge Graph|Knowledge Graph (KG)]] không có schema, được xây dựng từ toàn bộ corpus truy xuất thông qua [[Open Information Extraction (OpenIE)]] do [[Neocortex (HippoRAG)]] thực hiện. [[Knowledge Graph|KG]] này đóng vai trò là "chỉ mục vùng hải mã nhân tạo" (artificial hippocampal index).
*   **Lưu trữ liên kết:** [[Knowledge Graph|KG]] này lưu trữ các liên kết và hiệp hội giữa các đơn vị kiến thức (các nút và cạnh trong đồ thị), tương tự như cách Hippocampus lưu trữ các liên kết giữa các đơn vị bộ nhớ trên Neocortex.
*   **Thực hiện Pattern Completion:** Trong giai đoạn truy xuất trực tuyến (online retrieval), khi nhận được các tín hiệu một phần (query nodes) từ truy vấn, [[Hippocampus (HippoRAG)]] sử dụng thuật toán [[Personalized PageRank (PPR)]]. [[Personalized PageRank (PPR)]] khám phá các đường dẫn trong [[Knowledge Graph|KG]] từ các query nodes làm hạt giống, xác định các biểu đồ con liên quan và thực hiện suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop reasoning) trong một bước duy nhất. Quá trình này mô phỏng chức năng [[Pattern Completion (Memory)]] của Hippocampus tự nhiên.

Tóm lại, [[Hippocampus (HippoRAG)]] là "trung tâm bộ nhớ" của [[HippoRAG]], nơi kiến thức được lập chỉ mục và các liên kết được sử dụng để truy xuất thông tin một cách hiệu quả và thông minh.

## Liên quan
- [[Mem0]]
- [[Knowledge base]]
- [[GraphRAG]]
- [[Retrieval Encoders]]