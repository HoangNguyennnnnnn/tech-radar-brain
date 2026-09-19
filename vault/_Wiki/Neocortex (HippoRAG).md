---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Thành phần trong HippoRAG mô phỏng Neocortex, sử dụng LLM để trích xuất thực
  thể và chuyển đổi corpus thành Knowledge Graph không schema.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Neocortex (HippoRAG)

Trong kiến trúc [[Hippocampus (HippoRAG)|HippoRAG]], Neocortex (HippoRAG) là một thành phần nhân tạo mô phỏng chức năng của Neocortex trong [[Hippocampal Memory Indexing Theory]] của bộ não con người.

**Vai trò và Chức năng:**
*   **Xử lý đầu vào:** Neocortex (HippoRAG) được hiện thực hóa bằng một [[Large Language Model|LLM]] mạnh mẽ, được tinh chỉnh theo hướng dẫn (instruction-tuned LLM). Nó chịu trách nhiệm xử lý "đầu vào cảm nhận" (perceptual input), tức là các đoạn văn bản từ corpus.
*   **Chuyển đổi kiến thức:** Trong giai đoạn lập chỉ mục ngoại tuyến (offline indexing), Neocortex (HippoRAG) sử dụng [[Open Information Extraction (OpenIE)]] để chuyển đổi corpus thành các bộ ba [[Knowledge Graph|Knowledge Graph (KG)]] không có schema. Đây là bước đầu tiên để xây dựng "chỉ mục vùng hải mã nhân tạo" (artificial hippocampal index) của HippoRAG.
*   **Trích xuất thực thể truy vấn:** Trong giai đoạn truy xuất trực tuyến (online retrieval), Neocortex (HippoRAG) trích xuất một tập hợp các thực thể được đặt tên (named entities) nổi bật từ truy vấn của người dùng. Các thực thể này sau đó được sử dụng để liên kết với các nút trong [[Knowledge Graph|KG]] thông qua [[Retrieval Encoders]].

Tóm lại, Neocortex (HippoRAG) là bộ phận "nhận thức" của HippoRAG, chịu trách nhiệm hiểu và xử lý thông tin từ thế giới bên ngoài (corpus và truy vấn) để chuẩn bị cho việc lưu trữ và truy xuất bộ nhớ.

## Liên quan
- [[Hippocampus (HippoRAG)]]
- [[Thuật toán — Graph Boost (PPR)]]
- [[GraphRAG]]
- [[Pattern Completion (Memory)]]
- [[Mem0]]
- [[Retrieval Augmented Generation]]
- [[A-MEM (Agentic Memory)]]