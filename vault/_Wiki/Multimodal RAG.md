---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Biến thể của Retrieval Augmented Generation mở rộng khả năng truy xuất và tạo sinh câu trả lời từ nhiều loại dữ liệu đa phương tiện như hình ảnh và video."
aliases: ["MRAG"]
---

# Multimodal RAG

**Multimodal RAG (MRAG)** là một biến thể của [[Retrieval Augmented Generation]] mở rộng khả năng xử lý từ văn bản sang nhiều loại dữ liệu khác nhau, bao gồm hình ảnh và video, đồng thời.

## Mục tiêu
*   **Xử lý thông tin đa phương thức**: Cho phép hệ thống truy xuất và tạo sinh câu trả lời dựa trên sự kết hợp của văn bản, hình ảnh, video và các dạng dữ liệu khác.
*   **Hiểu ngữ cảnh toàn diện hơn**: Bằng cách tích hợp thông tin từ nhiều phương thức, MRAG có thể xây dựng một hiểu biết phong phú và toàn diện hơn về truy vấn và thế giới.
*   **Hỗ trợ các ứng dụng đa phương thức**: Mở rộng ứng dụng của RAG sang các lĩnh vực như mô tả hình ảnh, tóm tắt video, trả lời câu hỏi về nội dung đa phương tiện.

## Cách thức hoạt động
Trong Multimodal RAG, quá trình truy xuất không chỉ tìm kiếm các đoạn văn bản mà còn tìm kiếm các hình ảnh, video clip hoặc các đối tượng đa phương tiện khác có liên quan đến truy vấn. Điều này đòi hỏi:
*   **Chỉ mục đa phương thức**: [[Knowledge base|Cơ sở tri thức]] cần được lập chỉ mục không chỉ cho văn bản mà còn cho các embedding của hình ảnh và video.
*   **Truy xuất đa phương thức**: Các bộ truy xuất cần có khả năng xử lý truy vấn đa phương thức (ví dụ: truy vấn văn bản về một hình ảnh, hoặc truy vấn hình ảnh về một đoạn văn bản) và trả về các kết quả từ nhiều phương thức.
*   **Tạo sinh đa phương thức**: [[Large Language Model]] (LLM) hoặc các mô hình tạo sinh đa phương thức cần có khả năng tổng hợp thông tin từ các đầu vào đa phương thức để tạo ra câu trả lời phù hợp, có thể là văn bản, hình ảnh, hoặc sự kết hợp của cả hai.

Multimodal RAG là một lĩnh vực nghiên cứu đang phát triển nhanh chóng, tận dụng sự tiến bộ trong [[Multimodal AI]] để tạo ra các hệ thống RAG mạnh mẽ hơn, có khả năng tương tác với thế giới thực một cách toàn diện hơn.

## Liên quan
- [[Multi-modal Search]]
- [[Retrieval Augmented Generation]]
- [[MuSiQue (Benchmark)]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[RAG-RL]]
- [[RAG truyền thống]]
- [[Agentic RAG]]
- [[Corrective RAG]]
- [[Self-RAG]]
- [[Advanced RAG]]
- [[Microsoft GraphRAG]]
- [[GraphRAG]]
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]

