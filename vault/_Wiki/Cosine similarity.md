---
aliases:
- Cosine
- Độ tương đồng cosine
source_count: 1
sources:
- '[[Cosine_similarity|Wikipedia: Cosine similarity]]'
status: review
summary: Đo độ giống nhau giữa hai vector bằng cosin của góc (tích vô hướng / tích
  độ dài), chỉ phụ thuộc hướng, giá trị [−1, 1].
tags:
- type/concept
- domain/ml
type: concept
updated: 2026-06-22
---

# Cosine similarity

**Cosine similarity** đo độ giống nhau giữa hai vector khác 0 bằng **cosin của góc** giữa chúng:
tích vô hướng chia cho tích độ dài. Không phụ thuộc độ lớn vector, chỉ phụ thuộc **hướng**. Giá trị
trong [−1, 1]: cùng hướng = +1, vuông góc = 0, ngược hướng = −1 (với thành phần không âm thì [0, 1]).

## Vai trò trong dự án
Đây là **lõi của mọi liên kết tự động** ở đây (0 [[Large Language Model|LLM]]): [[Semantic Search]] trộn cosine với [[Thuật toán — BM25|BM25]];
`evolve_neighbors` và [[Tool — Dream (Nightly Dreaming)]] dùng cosine giữa vector các trang để tìm
trang **giống nhau mà chưa nối** (weak-tie). Vector lấy từ embedding ([[Vector Database]]).

## Liên quan
- [[Vector Database]] · [[Semantic Search]]
- [[Transformer (deep learning)]] — model sinh ra vector để so cosine.

## Nguồn
- [[Cosine_similarity|Wikipedia: Cosine similarity]]