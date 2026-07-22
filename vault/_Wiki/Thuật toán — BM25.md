---
aliases:
- BM25
- Okapi BM25
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-23'
---

# Thuật toán — BM25

**BM25** (Okapi BM25) là hàm xếp hạng **lexical** kinh điển của information retrieval: chấm điểm 1 tài liệu cho 1 query theo tần suất từ khoá, có bù độ dài. Trong project là nửa "lexical" của [[Thuật toán — Hybrid Search]] (`wiki.py` → `search()`).

## Công thức
Với mỗi từ `t` trong query:
```
score(D,t) = idf(t) · tf(t,D)·(k1+1) / ( tf(t,D) + k1·(1 − b + b·|D|/avgdl) )
idf(t)     = log( (N − df(t) + 0.5) / (df(t) + 0.5) + 1 )
```
- `tf` = số lần `t` trong tài liệu `D`; `df` = số tài liệu chứa `t`; `N` = tổng tài liệu; `avgdl` = độ dài trung bình.
- **k1 = 1.5** (độ bão hoà tần suất — nhắc 10 lần không gấp 10 điểm); **b = 0.75** (mức phạt tài liệu dài).
- `idf` hạ điểm từ phổ biến, nâng từ hiếm-mà-đúng.

## Vì sao cần (dù đã có embedding)
[[Cosine similarity|Cosine]]/embedding "mù" tên riêng, mã, viết tắt lạ (chưa từng thấy khi train). BM25 **khớp chữ chính xác** → bắt đúng "arXiv 2502.12110", "EmbeddingGemma", tên hàm. Trộn 50/50 với [[Cosine similarity|cosine]] trong hybrid để bù nhau.

## Trong project
- Tokenizer lọc **stopword Việt+Anh** + tách **bigram CJK** (tiếng Nhật không dấu-cách) → BM25 chạy đúng cho query đa ngữ.
- BM25 cũng là baseline công bằng của A1 trong eval harness (chunk raw + BM25) để tách lợi ích *paradigm* khỏi *retrieval*.

## Liên quan
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Hybrid Search]] · [[Semantic Search]]