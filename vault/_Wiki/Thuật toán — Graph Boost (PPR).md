---
aliases:
- Graph Boost
- PPR
- Personalized PageRank
- HippoRAG
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-23'
---

# Thuật toán — Graph Boost (PPR)

**Graph Boost** là prior **liên tưởng** trong [[Thuật toán — Hybrid Search]]: dùng **Personalized PageRank (PPR)** trên đồ thị wikilink sẵn có để kéo lên những trang mà kết quả top TRỎ tới. Ý tưởng theo **HippoRAG-2** (mô phỏng trí nhớ liên tưởng của hippocampus). File: `wiki.py` → `search(graph_boost=True, graph_weight=0.15)`.

## Cách chạy
1. Chạy hybrid ([[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]]) → lấy **seed** = top-8 trang liên quan nhất.
2. Chạy PPR trên đồ thị link: "đi bộ ngẫu nhiên có restart" xuất phát từ seed → trang được seed trỏ tới nhiều lần → điểm PPR cao.
3. Cộng `0.15 · ppr` vào điểm cuối.

**Van an toàn:** chỉ cộng cho trang **đã có ≥1 khớp chữ** ([[Thuật toán — BM25|bm25]] hoặc [[Cosine similarity|cosine]] > 0). Trang 0 liên quan không bị PPR "thổi" lên → không lạc đề.

## Vì sao hữu ích
Câu hỏi dạng **bản đồ / đa-hop**: trang đích có thể không khớp trực tiếp query, nhưng một trang "Bản đồ —" hay concept trung tâm **link thẳng tới nó**. PPR để cấu trúc liên kết tự nói lên độ liên quan → nổi trang đích lên mà không cần LLM. Đo golden: không thụt lùi recall, nhắm câu bản-đồ/đa-hop.

Bổ trợ cho [[Thuật toán — Cascade Auto-Wikilink & df-filter|autolink]]: chất lượng đồ thị link càng tốt thì graph boost càng chính xác → hai thứ cộng hưởng.

## Liên quan
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Hybrid Search]] · [[Knowledge Graph]] · [[GraphRAG]]