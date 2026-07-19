# Benchmark CÔNG KHAI — stack retrieval trên dữ liệu thật (0 LLM)

> `sb eval bench` · 2026-07-20 · ablation 5 arm · cùng tokenizer/BM25/embedding với prod (`wiki.search`).

## HotpotQA (EN, đa-hop) — 200 câu hỏi · 1991 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 74.5% | 69.8% | 0.830 |
| bm25 | 80.0% | 71.0% | 0.862 |
| hybrid-prod ★ | 81.0% | 77.0% | 0.884 |
| rrf | 79.5% | 74.0% | 0.864 |
| rrf+title | 74.5% | 65.8% | 0.814 |

## XQuAD-vi (Tiếng Việt) — 200 câu hỏi · 35 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 81.0% | 99.0% | 0.885 |
| bm25 ★ | 94.5% | 100.0% | 0.968 |
| hybrid-prod | 95.0% | 100.0% | 0.973 |
| rrf | 92.5% | 100.0% | 0.959 |
| rrf+title | 65.0% | 89.5% | 0.761 |

## JSQuAD-ja (Tiếng Nhật) — 200 câu hỏi · 51 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 51.5% | 83.5% | 0.638 |
| bm25 ★ | 89.5% | 97.0% | 0.928 |
| hybrid-prod | 91.0% | 96.5% | 0.934 |
| rrf | 76.0% | 95.0% | 0.844 |
| rrf+title | 50.0% | 90.5% | 0.667 |
