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

# Open Information Extraction (OpenIE)

Open Information Extraction (OpenIE) là một kỹ thuật được sử dụng trong giai đoạn lập chỉ mục ngoại tuyến (offline indexing) của [[HippoRAG]]. Mục tiêu của OpenIE là tự động trích xuất các bộ ba (triples) [[Knowledge Graph|Knowledge Graph (KG)]] từ văn bản mà không cần một schema được xác định trước.

**Vai trò trong [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
*   **Tạo [[Knowledge Graph]]:** Trong [[HippoRAG]], một [[Large Language Model|LLM]] mạnh mẽ (đóng vai trò [[Neocortex (HippoRAG)]]) được sử dụng để thực hiện OpenIE. Nó xử lý các đoạn văn bản từ một corpus và trích xuất các bộ ba [[Knowledge Graph|KG]] (ví dụ: (chủ thể, vị ngữ, đối tượng) như (Thomas, researches, Alzheimer’s) hoặc (Stanford, employs, Thomas)).
*   **Schemaless KG:** OpenIE tạo ra một [[Knowledge Graph|KG]] không có schema cố định, cho phép linh hoạt trong việc biểu diễn kiến thức mới.
*   **Hỗ trợ Pattern Separation:** Bằng cách trích xuất các tín hiệu nổi bật dưới dạng các cụm danh từ rời rạc thay vì các biểu diễn vector dày đặc, OpenIE góp phần vào chức năng [[Pattern Separation (Memory)]] của [[HippoRAG]], đảm bảo các biểu diễn cho các trải nghiệm khác biệt là duy nhất và chi tiết hơn.
*   **Xây dựng chỉ mục vùng hải mã nhân tạo:** [[Knowledge Graph|KG]] được tạo ra thông qua OpenIE chính là "chỉ mục vùng hải mã nhân tạo" (artificial hippocampal index) của [[HippoRAG]], đóng vai trò [[Hippocampus (HippoRAG)]].

OpenIE là một bước cơ bản để chuyển đổi corpus văn bản thành một cấu trúc đồ thị có thể được sử dụng để suy luận và truy xuất kiến thức hiệu quả trong [[HippoRAG]].

## Liên quan
- [[Named entity recognition]]
- [[GraphRAG]]
- [[Retrieval Encoders]]
- [[Personalized PageRank (PPR)]]