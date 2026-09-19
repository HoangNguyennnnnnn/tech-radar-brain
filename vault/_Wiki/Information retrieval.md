---
source_count: 2
sources:
- 00_Inbox\Information_retrieval.md
- '[[Information_retrieval|Information retrieval]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Khoa học và tác vụ xác định, tìm kiếm các tài nguyên thông tin, tài liệu hoặc cơ sở dữ liệu đáp ứng nhu cầu thông tin của người dùng."
aliases: ["Truy xuất thông tin", "Information search"]
---

# Information retrieval

Truy xuất thông tin (Information Retrieval - IR) là khoa học và tác vụ xác định, tìm kiếm các tài nguyên hệ thống thông tin, tài liệu, siêu dữ liệu hoặc cơ sở dữ liệu đa phương tiện đáp ứng nhu cầu thông tin của người dùng.

## Khái niệm và Mục tiêu Tổng quan

Truy xuất thông tin (Information retrieval) là khoa học và tác vụ tập trung vào việc xác định và trích xuất các tài nguyên hệ thống thông tin có liên quan trực tiếp đến một nhu cầu thông tin cụ thể (Information need) như được mô tả trong [[Retrieval Augmented Generation]] hay Information retrieval. Nhu cầu thông tin này thường được cụ thể hóa dưới dạng một truy vấn tìm kiếm (Search query) [[2WikiMultiHopQA (Benchmark)]].

Trong phạm vi Document retrieval, các truy vấn này có thể được xây dựng dựa trên lập chỉ mục toàn văn (full-text indexing) hoặc các phương pháp lập chỉ mục dựa trên nội dung khác nhằm khai thác tối ưu các cơ sở dữ liệu văn bản [[4-Signal Relevance Model]].

## Phạm vi Tài nguyên và Đa phương thức

Khoa học Information retrieval không chỉ giới hạn ở việc tìm kiếm tài liệu đơn thuần mà mở rộng ra toàn bộ các khía cạnh sau:
- Tìm kiếm thông tin ẩn chứa bên trong tài liệu.
- Tìm kiếm trực tiếp các tài liệu (Document retrieval).
- Tìm kiếm siêu dữ liệu (metadata) và các cơ sở dữ liệu chứa văn bản, hình ảnh hoặc âm thanh [[Thị giác Máy tính]].

Đặc biệt, trong các hệ thống hiện đại, Cross-modal retrieval đóng vai trò then chốt khi cho phép thực hiện tác vụ truy xuất bắc cầu qua lại giữa các phương thức dữ liệu khác nhau (ví dụ: từ văn bản sang hình ảnh hoặc âm thanh) [[Multimodal RAG]].

| Khía cạnh IR | Mô tả chi tiết | Ứng dụng tiêu biểu |
| :--- | :--- | :--- |
| **Document Retrieval** | Dựa trên full-text hoặc content-based indexing | [[Naive RAG]], [[Hybrid Retrieval (GraphRAG)]] |
| **Metadata & Media** | Tìm kiếm văn bản, hình ảnh, âm thanh | [[Multi-modal Search]], [[Multimodal AI]] |
| **Cross-modal Retrieval** | Truy vấn chéo giữa các phương thức dữ liệu khác nhau | [[Vector Database]], [[GraphRAG]] |

## Liên quan
- [[Ontology (information science)]]
- [[Adaptive Retrieval and Classification]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]