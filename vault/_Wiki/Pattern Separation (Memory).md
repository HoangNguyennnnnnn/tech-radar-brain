---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Khả năng phân biệt các trải nghiệm tương tự để tránh chồng chéo ký ức, được
  HippoRAG thực hiện thông qua trích xuất cụm danh từ rời rạc.
tags:
- type/concept
type: concept
updated: '2026-07-23'
aliases: []
---

# Pattern Separation (Memory)

Pattern Separation (Memory) là một trong hai mục tiêu chính của [[Long-Term Memory (AI)|bộ nhớ dài hạn]] ở người, theo [[Hippocampal Memory Indexing Theory]].

**Khái niệm:**
*   Pattern Separation (Memory) là khả năng đảm bảo rằng các biểu diễn của các trải nghiệm cảm nhận khác biệt là duy nhất và không bị chồng chéo. Điều này giúp tránh nhầm lẫn giữa các ký ức tương tự và cho phép phân biệt rõ ràng giữa chúng.
*   Trong bộ não con người, chức năng này chủ yếu được thực hiện trong quá trình mã hóa bộ nhớ, khi các kích thích cảm nhận được xử lý và lập chỉ mục bởi Hippocampus.

**Trong [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
[[Hippocampus (HippoRAG)|HippoRAG]] mô phỏng Pattern Separation (Memory) trong giai đoạn lập chỉ mục ngoại tuyến (offline indexing):
*   Thay vì sử dụng các biểu diễn vector dày đặc (dense vector representations) có thể dẫn đến sự pha loãng thông tin, HippoRAG sử dụng [[Large Language Model|LLM]] (đóng vai trò [[Neocortex (HippoRAG)]]) để trích xuất các tín hiệu nổi bật từ các đoạn văn bản dưới dạng các cụm danh từ rời rạc thông qua [[Open Information Extraction (OpenIE)]].
*   Việc sử dụng các cụm danh từ rời rạc này cho phép phân tách mẫu (pattern separation) chi tiết hơn, đảm bảo rằng các đơn vị kiến thức khác biệt được biểu diễn một cách độc đáo trong [[Knowledge Graph|Knowledge Graph (KG)]] (chỉ mục vùng hải mã nhân tạo).

Khả năng phân tách mẫu hiệu quả là rất quan trọng để xây dựng một hệ thống bộ nhớ có thể xử lý lượng lớn thông tin mới mà không bị nhầm lẫn hoặc [[Catastrophic Forgetting]].

## Liên quan
- [[Forgetting curve]]
- [[Mem0]]
- [[Pattern Completion (Memory)]]