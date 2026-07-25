# Benchmark CÔNG KHAI — stack retrieval trên dữ liệu thật (0 LLM)

> `sb eval bench` · 2026-07-26 · ablation 5 arm · cùng tokenizer/BM25/embedding với prod (`wiki.search`).

## HotpotQA (EN, đa-hop) — 200 câu hỏi · 1991 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense ★ | 87.0% | 87.5% | 0.925 |
| bm25 | 80.0% | 71.0% | 0.862 |
| hybrid-prod | 86.0% | 81.5% | 0.916 |
| rrf | 83.0% | 83.8% | 0.896 |
| rrf+title | 76.5% | 67.5% | 0.834 |

## XQuAD-vi (Tiếng Việt) — 200 câu hỏi · 35 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 94.0% | 99.5% | 0.966 |
| bm25 ★ | 94.5% | 100.0% | 0.968 |
| hybrid-prod | 96.0% | 100.0% | 0.980 |
| rrf | 97.0% | 100.0% | 0.985 |
| rrf+title | 68.0% | 89.5% | 0.780 |

## JSQuAD-ja (Tiếng Nhật) — 200 câu hỏi · 51 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 75.5% | 95.5% | 0.840 |
| bm25 | 89.5% | 97.0% | 0.928 |
| hybrid-prod ★ | 91.5% | 98.0% | 0.941 |
| rrf | 82.0% | 97.5% | 0.890 |
| rrf+title | 46.0% | 92.0% | 0.646 |
