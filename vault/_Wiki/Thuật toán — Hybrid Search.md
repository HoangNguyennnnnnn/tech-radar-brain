---
aliases:
- Hybrid Search
- Tìm kiếm lai
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: 2026-07-22
---

# Thuật toán — Hybrid Search

**Hybrid Search** là hàm xếp hạng trang wiki của project, trộn tín hiệu **lexical** ([[Thuật toán — BM25|BM25]]) và **semantic** ([[Cosine similarity]]) rồi cộng vài prior nhẹ. File `tools/secondbrain/wiki.py` → `search()`. Đây là lõi của `sb wiki search` và bước truy hồi trước mọi câu trả lời.

## Công thức điểm

```
score = relevance
      + 0.20 · title_bonus        (tỷ lệ từ query xuất hiện trong TIÊU ĐỀ)
      + 0.10 · recency            (decay nửa đời 180 ngày)
      + 0.15 · graph_ppr          (Personalized PageRank tren do thi link)
relevance = 0.5 · cosine_norm + 0.5 · bm25_norm     (mỗi cái chuẩn hoá [0,1])
```

- **Van precision:** trang có `bm25 = cosine = 0` (0 khớp chữ) bị **loại thẳng** → recency/graph KHÔNG kéo trang lạc đề lên.
- **Chuẩn hoá min-max** từng tín hiệu trước khi trộn → 2 thang khác nhau ([[Thuật toán — BM25|BM25]] vô hạn, [[Cosine similarity|cosine]] [−1,1]) so được với nhau.
- Loại trang `archived`/`superseded` (temporal hygiene). Fallback **[[Thuật toán — BM25|BM25]]-only** nếu embedding lỗi/offline.

## Vì sao trộn (không chỉ 1)
- **[[Thuật toán — BM25|BM25]]** giỏi khớp từ CHÍNH XÁC (tên riêng, mã, thuật ngữ) nhưng "mù" từ đồng nghĩa.
- **[[Cosine similarity|Cosine]]** giỏi NGHĨA (câu hỏi diễn giải khác từ) nhưng dễ kéo trang "chung chung gần nghĩa".
- Trộn 50/50 → bù điểm yếu của nhau. Thưởng **tiêu đề** giải bài "tìm đúng trang tên nó"; **recency** ưu tiên mới NHẸ (không lấn nghĩa); **[[Thuật toán — Graph Boost (PPR)|graph boost]]** ([[Thuật toán — Graph Boost (PPR)|PPR]] kiểu [[Thuật toán — Graph Boost (PPR)|HippoRAG]]-2) kéo trang mà các hit đầu TRỎ tới lên — trí nhớ liên tưởng.

## Tính nhanh
Điểm dùng **numpy matmul** (không vòng Python) + [[Thuật toán — BM25|BM25]] chuẩn bị 1 lần → nhanh ~35× phần tính điểm, parity với bản cũ. `_page_vectors` cache đĩa toàn bộ trang → chỉ embed query mỗi lần hỏi.

## Cách dùng
```bash
sb wiki search "GraphRAG là gì"          # bảng Score / Trang / Snippet
SB_RERANKER=1 sb wiki search "..."       # + cross-encoder rerank top-20 (opt-in)
```

## Liên quan
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Tool — Truy hồi (Search, Query, Ask)]]
- [[Cosine similarity]] · [[Retrieval Augmented Generation]] · [[Semantic Search]]