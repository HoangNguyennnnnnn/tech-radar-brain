# Báo cáo eval — Compiled Wiki (A2) vs Naive RAG (A1)

> `sb eval qa` · 2026-07-21 · 23 câu · k=8 · 0 LLM.

## Recall@k (gold_notes)
| Arm | Cấu hình | Recall@k |
|---|---|---|
| A1 | Naive RAG (chunk raw + cosine thuần) | 34.8% |
| A1-hybrid | Naive RAG + BM25 (baseline CÔNG BẰNG) | 34.8% |
| A2 | Compiled wiki (hybrid + sources) | 95.7% |

> A1-hybrid dùng CÙNG thuật toán hybrid với A2, chỉ khác truy trên chunk raw thay vì trang compiled → phần A2 vượt A1-hybrid = lợi ích RIÊNG của paradigm LLM-Wiki (đã tách khỏi lợi ích retrieval). A1→A1-hybrid = lợi ích của hybrid retrieval.

**H2:** ✅ A2 ≥ A1 (ủng hộ H2)

## Recall theo loại câu (A2)
| Loại | Recall@k |
|---|---|
| abstention | 0.0% |
| multi-hop | 100.0% |
| single-hop | 100.0% |
