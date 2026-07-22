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
## JSQuAD-ja (Tiếng Nhật) — 200 câu hỏi · 51 documents

> Chạy riêng `--sets jsquad-ja` 2026-07-20 (EN+VI ở trên chạy 2026-07-19).

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 66.5% | 87.5% | 0.751 |
| bm25 | 89.5% | 97.0% | 0.928 |
| hybrid-prod ★ | 90.5% | 97.5% | 0.934 |
| rrf | 77.5% | 96.0% | 0.850 |
| rrf+title | 50.5% | 91.0% | 0.659 |

> So mpnet (bench-public.md): Qwen3 vá dense JA 51.5→66.5 hit@1 nhưng hybrid HOÀ
> (90.5 vs 91.0, MRR 0.934 = 0.934) — BM25 bigram CJK đã gánh tiếng Nhật ở tầng fusion,
> nên kết luận "giữ mpnet mặc định" KHÔNG đổi. Lợi thế thật của Qwen3 chỉ còn đa-hop EN.

> **CẬP NHẬT 2026-07-21 (kết luận trên đã bị vượt):** mpnet sau đó bị **EmbeddingGemma-300M**
> thay làm MẶC ĐỊNH — thắng cả mpnet lẫn Qwen3 ở EN+JA, dense+hybrid (`docs/eval/bench-embeddinggemma.md`).
> mpnet/Qwen3 nay đều opt-in qua `SB_EMBEDDING_MODEL`. Trang này giữ lại làm bối cảnh 2026-07-19.
