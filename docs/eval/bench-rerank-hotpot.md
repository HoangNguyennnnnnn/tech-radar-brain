# Benchmark reranker — cross-encoder re-score (opt-in) trên HotpotQA (0 LLM)

> `SB_BENCH_RERANK=1 sb eval bench --sets hotpot` · 2026-07-20 · ablation 6 arm ·
> cùng tokenizer/BM25/embedding với prod (`wiki.search`), reranker = `Xenova/ms-marco-MiniLM-L-6-v2`.

## HotpotQA (EN, đa-hop) — 200 câu hỏi · 1991 documents

| Arm | hit@1 | recall@5 | MRR@10 |
|---|---:|---:|---:|
| dense | 74.5% | 69.8% | 0.830 |
| bm25 | 80.0% | 71.0% | 0.862 |
| hybrid-prod | 81.0% | 77.0% | 0.884 |
| rrf | 79.5% | 74.0% | 0.864 |
| rrf+title | 74.5% | 65.8% | 0.814 |
| hybrid+rerank ★ | 91.0% | 83.2% | 0.944 |

## Kết luận

- **Reranker THẮNG LỚN trên đa-hop EN**: +10.0pp hit@1 (81→91), +6.2pp recall@5 (77→83.2),
  MRR 0.884→0.944 so với hybrid-prod. Đây là điểm yếu cũ đã chẩn đoán (Hotpot đa-hop) →
  cross-encoder đọc CẢ query lẫn đoạn trong 1 lượt, bắt được liên quan mà bi-encoder bỏ sót.
- **5 arm gốc ra ĐÚNG số như `bench-public.md`** → xác nhận tối ưu numpy (cosine matmul +
  BM25 prep 1 lần) KHÔNG làm sai kết quả; phần tính điểm nhanh 35× (58.6s→1.7s, micro-bench).
- **Chi phí (máy CPU của chủ nhân)**: reranker chấm 20 cặp/câu hỏi ≈ 2–4s/câu (đoạn dài),
  chỉ trả lúc query, KHÔNG cần embed lại corpus. Model MiniLM-L6 22M ~90MB, tải 1 lần.
- Tiếng Việt/Nhật KHÔNG đo lại vì đã bão hoà (XQuAD-vi 100% recall@5, JSQuAD-ja 96.5%) —
  reranker MiniLM thiên tiếng Anh, không kỳ vọng giúp thêm ở 2 ngữ này.

## Khuyến nghị

Reranker để **opt-in** (`SB_RERANKER=1`), MẶC ĐỊNH TẮT: chỉ bật khi truy vấn kiến thức
tiếng Anh đa-hop và chấp nhận +2–4s/câu. Vault cá nhân (tiếng Việt, phần lớn single-hop)
không cần — golden set thật đo được 80.0% = 80.0% (không đổi, không hại).
