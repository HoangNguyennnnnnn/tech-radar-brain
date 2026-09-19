---
source_count: 11
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[Retrieval_augmented_generation|Retrieval augmented generation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-09-18'
summary: "Kỹ thuật cho phép LLM truy xuất và tích hợp thông tin từ nguồn dữ liệu bên ngoài để tạo câu trả lời chính xác và cập nhật."
---

# Retrieval-Augmented Generation

Cơ chế truy xuất và tích hợp thông tin từ nguồn dữ liệu bên ngoài giúp mô hình sử dụng dữ liệu cập nhật hoặc đặc thù mà không cần huấn luyện lại.

## Tổng quan và Nguồn gốc

Retrieval-Augmented Generation (RAG) là một kỹ thuật tiên tiến được đề xuất lần đầu tiên vào năm 2020 ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}. Công nghệ này cho phép các [[Large Language Model]] truy xuất và kết hợp các thông tin mới từ các nguồn dữ liệu bên ngoài hệ thống huấn luyện gốc ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}.

## Ứng dụng và Lợi ích

Nhờ có cơ chế RAG, các mô hình ngôn ngữ lớn có thể tận dụng dữ liệu theo từng lĩnh vực cụ thể (domain-specific) cũng như các thông tin mới được cập nhật liên tục — những yếu tố vốn không có sẵn trong tập dữ liệu huấn luyện ban đầu ^{ref:00_Inbox/Retrieval_augmented_generation.md#chunk_0}. Phương pháp này đóng vai trò quan trọng trong hệ sinh thái của các hệ thống tri thức, kết hợp chặt chẽ với các phương pháp như [[Advanced RAG]], [[Modular RAG]], và các mô hình [[Bản đồ — Các biến thể RAG SOTA]] để tối ưu hóa hiệu suất truy hồi thông tin.

## Liên quan
- [[Retrieval & Search Performance Metrics]]
- [[Augmentation (LLM)]]
- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[Query Expansion (RAG)]]
- [[Multimodal RAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]