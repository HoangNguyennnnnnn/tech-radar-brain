# Benchmark CÔNG KHAI — stack retrieval trên dữ liệu thật (0 LLM)

> `sb eval bench` · 2026-07-19 · ablation 5 arm · cùng tokenizer/BM25/embedding với prod (`wiki.search`).

## HotpotQA (EN, đa-hop) — 200 câu hỏi · 1991 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense ★ | 83.0% | 78.8% | 0.897 |
| bm25 | 80.0% | 71.0% | 0.862 |
| hybrid-prod | 85.0% | 77.5% | 0.901 |
| rrf | 79.5% | 77.8% | 0.873 |
| rrf+title | 74.5% | 66.0% | 0.822 |

## XQuAD-vi (Tiếng Việt) — 200 câu hỏi · 35 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense ★ | 89.5% | 100.0% | 0.942 |
| bm25 | 94.5% | 100.0% | 0.968 |
| hybrid-prod | 95.0% | 100.0% | 0.973 |
| rrf | 91.5% | 100.0% | 0.957 |
| rrf+title | 65.0% | 89.5% | 0.763 |
