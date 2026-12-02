---
type: concept
source_count: 2
sources:
- 2026-07-23_240514831_HippoRAG
- Vector_database
status: draft
summary: Các bộ mã hóa dày đặc (dense encoders) giúp liên kết truy vấn với các nút
  trong Knowledge Graph để hỗ trợ truy xuất thông tin.
tags:
- type/concept
updated: '2026-12-03'
aliases:
- Bộ mã hóa truy xuất
---

# Retrieval Encoders

Retrieval Encoders là các thành phần trong [[Hippocampus (HippoRAG)|HippoRAG]] đóng vai trò tương tự như [[Parahippocampal Regions (HippoRAG)]] trong bộ não con người. Chúng là các bộ mã hóa dày đặc (dense encoders) có sẵn, được tinh chỉnh cho mục đích truy xuất.

**Chức năng trong [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
1.  **Trong giai đoạn lập chỉ mục ngoại tuyến (Offline Indexing):**
    *   Retrieval Encoders được sử dụng để tạo ra các cạnh bổ sung giữa các cụm danh từ tương tự nhưng không hoàn toàn giống nhau trong [[Knowledge Graph|Knowledge Graph (KG)]].
    *   Điều này giúp phát hiện từ đồng nghĩa và tăng cường khả năng liên kết thông tin, hỗ trợ chức năng [[Pattern Completion (Memory)]] sau này.
2.  **Trong giai đoạn truy xuất trực tuyến (Online Retrieval):**
    *   Khi một truy vấn được đưa ra, [[Large Language Model|LLM]] (đóng vai trò [[Neocortex (HippoRAG)]]) trích xuất các thực thể được đặt tên (query named entities).
    *   Retrieval Encoders sau đó được sử dụng để liên kết các thực thể này với các nút hiện có trong [[Knowledge Graph|KG]] dựa trên độ tương đồng. Các nút được chọn này trở thành "query nodes" (nút truy vấn), đóng vai trò là tín hiệu một phần để khởi tạo [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Personalized PageRank (PPR)]].

Bên cạnh đó, các mô hình mã hóa truy xuất này có liên quan chặt chẽ với các Recommendations Engines (Hệ thống gợi ý) — những hệ thống phần mềm được thiết kế để gợi ý các mục (sản phẩm, nội dung, dịch vụ, v.v.) cho người dùng dựa trên sở thích, hành vi trong quá khứ hoặc sự tương tác của họ. Các Recommendations Engines này có thể sử dụng [[Vector Database]] để tìm kiếm các mục tương tự với những gì người dùng đã tương tác hoặc để xác định các người dùng có sở thích tương tự. Bằng cách biểu diễn các mục và người dùng dưới dạng vector embedding, hệ thống có thể nhanh chóng tính toán độ tương đồng và đưa ra các gợi ý phù hợp.

Tóm lại, Retrieval Encoders là cầu nối quan trọng giữa các thành phần của HippoRAG, đảm bảo rằng các thông tin liên quan được kết nối trong [[Knowledge Graph|KG]] và các truy vấn có thể được ánh xạ hiệu quả tới các điểm khởi đầu trong đồ thị để truy xuất.

## Liên quan
- [[Information retrieval]]
- [[Query Rewriting (RAG)]]
- [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[Hippocampus (HippoRAG)]]
- [[Open Information Extraction (OpenIE)]]
- [[Vector Database]]