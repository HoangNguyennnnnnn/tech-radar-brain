---
aliases:
- Semantic Search
- Tìm kiếm ngữ nghĩa
source_count: 2
sources:
- '[[Semantic_search|Wikipedia: Semantic search]]'
- '[[Information_retrieval|Wikipedia: IR]]'
status: review
summary: Tìm kiếm theo nghĩa (hiểu ý định + ngữ cảnh) thay vì khớp từ khoá — dùng
  vector embedding.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-23'
---

# Semantic Search

Tìm kiếm **theo nghĩa** thay vì khớp từ khoá (lexical). Hiểu *ý định* của người hỏi và ngữ
cảnh của từ trong tài liệu để trả kết quả liên quan hơn. Hệ hiện đại dùng **vector embedding**
(qua [[Vector Database]]) — biến từ/câu/tài liệu thành vector số, so khớp theo nghĩa.

Trong dự án này, search wiki là **hybrid**: [[Thuật toán — BM25|BM25]] (lexical) + [[Cosine similarity|cosine]] (semantic) gộp lại — bắt
được cả khớp từ khoá lẫn gần nghĩa. Là nền cho `sb wiki query` / [[Retrieval Augmented Generation]].

## Nguồn
- [[Semantic_search|Wikipedia: Semantic search]]
- [[Information_retrieval|Wikipedia: Information retrieval]]

## Liên quan
- [[Thuật toán — Reranker (Cross-Encoder)]]