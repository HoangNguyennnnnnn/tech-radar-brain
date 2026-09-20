# Thưởng khớp TÊN — "nhắc đủ tên → trang chủ thể" (0 LLM)

> 2026-09-19 · A/B trên cùng embed/BM25 (EmbeddingGemma-300M), chỉ đổi thành phần `0.2 × title_bonus`
> của `hybrid-prod`. Cũ: tỷ lệ từ query nằm trong tiêu đề. Mới: `retrieval._name_bonus` — như cũ, nhưng
> query NHẮC ĐỦ 1 tên/alias → sàn `_MENTION`; tên bị tên dài hơn (cũng được nhắc) bao trùm thì không
> tính (longest-match: `RAG` ⊂ `Agentic RAG`). `sb eval bench` nay dùng CHUNG hàm này.

## Vì sao

Golden vault: "Mem0 ra quyết định gì khi ghi một fact mới?" xếp trang **Mem0** hạng 5 — tên 1 từ trong
câu 7 từ chỉ được thưởng 1/7, thua các trang tổng quan nhắc Mem0 nhiều lần.

## Benchmark công khai (200 câu/bộ)

| Bộ | Biến thể | hit@1 | recall@5 | MRR@10 |
|---|---|---:|---:|---:|
| HotpotQA (EN, đa-hop, 1991 doc) | cũ | 86.0% | 81.5% | 0.916 |
| | `_MENTION`=0.3 | 87.0% | 81.5% | 0.921 |
| | **`_MENTION`=0.5 ★** | **87.0%** | **82.2%** | **0.921** |
| | `_MENTION`=1.0 | 83.5% | 83.2% | 0.904 |
| XQuAD-vi (35 doc) | cũ = mọi mức | 96.0% | 100.0% | 0.980 |
| JSQuAD-ja (51 doc) | cũ = mọi mức | 91.5% | 98.0% | 0.941 |

## Golden vault (40 câu, `query_context` production, hạng trang-gold đầu tiên)

| | @1 | @3 | MRR |
|---|---:|---:|---:|
| Trước đợt: code cũ (search chỉ tiêu đề + thân), vault trước dọn | 80.0% | 95.0% | 0.870 |
| Code cũ, vault sau dọn (summary/alias/sources 105 trang) | 82.5% | 95.0% | 0.887 |
| + tên/alias/summary vào BM25 + embed | 90.0% | 97.5% | 0.934 |
| + `_MENTION`=0.5 | 92.5% | 100.0% | 0.954 |
| + sửa nhãn golden (trang `Expert Systems` trả lời nguyên văn) + MOC auto-concept | 95.0% | 100.0% | 0.971 |

## Kết luận

- 0.5 là điểm ngọt: nâng HotpotQA (câu nhắc tên thực thể) lẫn golden, không đổi VI/JA. 1.0 quá tay —
  trang được nhắc tên đè cả trang liên quan hơn (hit@1 Hotpot −2.5pp).
- Còn hụt @1: "Mem0 …" (hạng 3 — 2 trang tổng quan nhắc Mem0 dày hơn), "cryptocurrency wallet" (hạng 2 sau
  trang Cryptocurrency). Không chỉnh thêm để tránh khớp quá sát 40 câu.
