# Báo cáo eval — Compiled Wiki (A2) vs Naive RAG (A1)

> `sb eval qa` · 2026-07-19 · 5 câu · k=8 · 0 LLM.

## Recall@k (gold_notes)
| Arm | Cấu hình | Recall@k |
|---|---|---|
| A1 | Naive RAG (chunk raw + embed) | 20.0% |
| A2 | Compiled wiki (hybrid + sources) | 80.0% |

**H2:** ✅ A2 ≥ A1 (ủng hộ H2)

## Recall theo loại câu (A2)
| Loại | Recall@k |
|---|---|
| abstention | 0.0% |
| single-hop | 100.0% |
