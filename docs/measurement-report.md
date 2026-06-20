# Báo cáo đo lường hiệu quả — LLM-Wiki

> Sinh tự động: `sb wiki measure --report` · 2026-06-20 · **0 LLM** (deterministic, tái lập được).

## Quy mô
- **6 trang wiki** (concept: 6)

## Chỉ số (đề bài: 知識の再利用率 + 回想検索の精度・スピード)
| Chỉ số | Giá trị | Target | |
|---|---|---|---|
| Tỷ lệ tái sử dụng kiến thức (trang có link) | 100.0% | > 70% | ✅ |
| Retrieval recall@5 (self-test) | 100.0% | > 80% | ✅ |
| Search latency (median) | 14 ms | < 1000 ms | ✅ |
| Tỷ lệ orphan (cô lập) | 0.0% | thấp | — |
| Broken links / mâu thuẫn | 1 / 0 | 0 | ⚠️ |

## Cách đo
- **Tái sử dụng**: % trang có ≥1 `[[wikilink]]` nối tới/từ trang wiki khác (không cô lập).
- **Recall@5**: với mỗi trang, query bằng ~10 từ trong nội dung → trang đó có nằm trong top-5
  hybrid search (BM25+cosine) không. Đo trên chính wiki, không cần nhãn ngoài.
- **Latency**: trung vị thời gian 1 query (đã có embedding cache).

## Chi phí token
Đo lường + search + lint = **0 token**. Chỉ `ingest` gọi LLM; ledger bỏ qua nguồn chưa đổi.

> Kiểm chứng "thông tin dư thừa làm kém đi": xem `docs/noise-verification.md`.
