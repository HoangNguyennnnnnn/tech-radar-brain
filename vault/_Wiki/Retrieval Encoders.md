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

# Retrieval Encoders

[[Retrieval Encoders]] là các thành phần trong [[HippoRAG]] đóng vai trò tương tự như [[Parahippocampal Regions (HippoRAG)]] trong bộ não con người. Chúng là các bộ mã hóa dày đặc (dense encoders) có sẵn, được tinh chỉnh cho mục đích truy xuất.

**Chức năng trong HippoRAG:**
1.  **Trong giai đoạn lập chỉ mục ngoại tuyến (Offline Indexing):**
    *   [[Retrieval Encoders]] được sử dụng để tạo ra các cạnh bổ sung giữa các cụm danh từ tương tự nhưng không hoàn toàn giống nhau trong [[Knowledge Graph|Knowledge Graph (KG)]].
    *   Điều này giúp phát hiện từ đồng nghĩa và tăng cường khả năng liên kết thông tin, hỗ trợ chức năng [[Pattern Completion (Memory)]] sau này.
2.  **Trong giai đoạn truy xuất trực tuyến (Online Retrieval):**
    *   Khi một truy vấn được đưa ra, [[Large Language Model|LLM]] (đóng vai trò [[Neocortex (HippoRAG)]]) trích xuất các thực thể được đặt tên (query named entities).
    *   [[Retrieval Encoders]] sau đó được sử dụng để liên kết các thực thể này với các nút hiện có trong [[Knowledge Graph|KG]] dựa trên độ tương đồng. Các nút được chọn này trở thành "query nodes" (nút truy vấn), đóng vai trò là tín hiệu một phần để khởi tạo thuật toán [[Personalized PageRank (PPR)]].

Tóm lại, [[Retrieval Encoders]] là cầu nối quan trọng giữa các thành phần của [[HippoRAG]], đảm bảo rằng các thông tin liên quan được kết nối trong [[Knowledge Graph|KG]] và các truy vấn có thể được ánh xạ hiệu quả tới các điểm khởi đầu trong đồ thị để truy xuất.

## Liên quan
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[Hippocampus (HippoRAG)]]
- [[Open Information Extraction (OpenIE)]]