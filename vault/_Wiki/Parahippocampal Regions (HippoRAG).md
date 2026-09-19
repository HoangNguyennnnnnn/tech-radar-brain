---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Thành phần trong kiến trúc HippoRAG mô phỏng chức năng định tuyến và liên
  kết thông tin giữa Neocortex và Hippocampus.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Parahippocampal Regions (HippoRAG)

Trong kiến trúc [[Hippocampus (HippoRAG)|HippoRAG]], Parahippocampal Regions (HippoRAG) là một thành phần nhân tạo mô phỏng chức năng của Parahippocampal Regions (PHR) trong [[Hippocampal Memory Indexing Theory]] của bộ não con người.

**Vai trò và Chức năng:**
*   **Cầu nối:** Parahippocampal Regions (HippoRAG) được hiện thực hóa bằng các [[Retrieval Encoders]] có sẵn, được tinh chỉnh cho mục đích truy xuất. Chúng đóng vai trò là cầu nối giữa [[Neocortex (HippoRAG)]] (LLM) và [[Hippocampus (HippoRAG)]] ([[Knowledge Graph]]).
*   **Định tuyến thông tin:** Trong giai đoạn lập chỉ mục ngoại tuyến (offline indexing), [[Retrieval Encoders]] định tuyến các đặc trưng đã được xử lý (dưới dạng các cụm danh từ) từ [[Neocortex (HippoRAG)]] đến [[Hippocampus (HippoRAG)]] để lập chỉ mục.
*   **Phát hiện từ đồng nghĩa:** Chúng cung cấp các cạnh bổ sung giữa các cụm danh từ tương tự nhưng không hoàn toàn giống nhau trong [[Knowledge Graph|KG]], giúp phát hiện từ đồng nghĩa và tăng cường khả năng liên kết, hỗ trợ [[Pattern Completion (Memory)]].
*   **Liên kết truy vấn:** Trong giai đoạn truy xuất trực tuyến (online retrieval), [[Retrieval Encoders]] liên kết các thực thể được đặt tên (query named entities) được trích xuất bởi [[Neocortex (HippoRAG)]] với các nút tương ứng trong [[Knowledge Graph|KG]] dựa trên độ tương đồng.

Tóm lại, Parahippocampal Regions (HippoRAG) đảm bảo luồng thông tin hiệu quả và chính xác giữa các thành phần "vỏ não" và "hải mã" của HippoRAG, cho phép tích hợp và truy xuất kiến thức một cách mạch lạc.

## Liên quan
- [[Đánh giá và Phân tích Thực nghiệm của HippoRAG]]
- [[Personalized PageRank (PPR)]]
- [[Thuật toán — Graph Boost (PPR)]]