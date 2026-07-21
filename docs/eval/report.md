# Báo cáo eval — Compiled Wiki (A2) vs Naive RAG (A1)

> `sb eval qa` · 2026-07-21 · 23 câu · k=8 · 0 LLM.

## Recall@k (gold_notes)
| Arm | Cấu hình | Recall@k |
|---|---|---|
| A1 | Naive RAG (chunk raw + embed) | 34.8% |
| A2 | Compiled wiki (hybrid + sources) | 95.7% |

**H2:** ✅ A2 ≥ A1 (ủng hộ H2)

## Recall theo loại câu (A2)
| Loại | Recall@k |
|---|---|
| abstention | 0.0% |
| multi-hop | 100.0% |
| single-hop | 100.0% |
