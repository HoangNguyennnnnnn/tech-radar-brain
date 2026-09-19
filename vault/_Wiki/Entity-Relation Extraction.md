---
source_count: 1
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Quá trình tự động nhận diện thực thể và mối quan hệ từ văn bản phi cấu trúc để xây dựng Knowledge Graph trong kiến trúc GraphRAG."
aliases: ["Trích xuất Thực thể và Quan hệ"]
---

# Entity-Relation Extraction

Entity-Relation Extraction (Trích xuất Thực thể và Quan hệ) là quá trình tự động nhận diện và trích xuất các Thực thể (Nodes) (ví dụ: người, địa điểm, tổ chức, sự kiện) và các Mối quan hệ (Edges) giữa chúng từ văn bản phi cấu trúc.

Trong kiến trúc [[GraphRAG]], đây là bước đầu tiên và quan trọng, nơi một [[Large Language Model]] (LLM) được sử dụng để phân tích tài liệu. Mục tiêu là chuyển đổi thông tin dạng văn bản thành một cấu trúc dữ liệu có tổ chức, cụ thể là các Thực thể (Nodes) và Mối quan hệ (Edges) để xây dựng [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs).

Quá trình này cho phép hệ thống hiểu sâu hơn về ngữ nghĩa và các liên kết tiềm ẩn trong dữ liệu, vượt qua giới hạn của việc xử lý văn bản phẳng.

## Liên quan
- [[Graph database]]
- [[Knowledge base]]
- [[Open Information Extraction (OpenIE)]]
- [[Community structure]]
- [[Ontology (information science)]]
- [[Self-RAG]]
- [[Retrieval Augmented Generation]]
- [[Community Detection (GraphRAG)]]
- [[Microsoft GraphRAG]]
- [[Named entity recognition]]