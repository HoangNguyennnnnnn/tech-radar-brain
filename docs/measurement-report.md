# Báo cáo đo lường hiệu quả — LLM-Wiki

> Sinh tự động: `sb wiki measure --report` · 2026-07-25 · **0 LLM** (deterministic, tái lập được).

## Quy mô
- **455 trang wiki** (concept: 378 · entity: 3 · guide: 23 · moc: 7 · note: 44)

## Chỉ số (đề bài: 知識の再利用率 + 回想検索の精度・スピード)
| Chỉ số | Giá trị | Target | |
|---|---|---|---|
| Tỷ lệ tái sử dụng kiến thức (trang có link) | 99.3% | > 70% | ✅ |
| Retrieval recall@5 (self-test) | 99.6% | > 80% | ✅ |
| Search latency (median) | 1458 ms | < 1000 ms | ⚠️ |
| Tỷ lệ orphan (cô lập) | 1.1% | thấp | — |
| Broken links / mâu thuẫn | 0 / 0 | 0 | ✅ |

## Chi phí nhập liệu ↔ Hiệu quả (入力コストと効果のバランス)
| Chỉ số | Giá trị | Ý nghĩa |
|---|---|---|
| Nguồn raw đã thả (00_Inbox) | 69 | công sức NHẬP của người (trả 1 lần) |
| Trang wiki hiệu lực | 455 | đơn vị tri thức tái dùng được |
| Trang / nguồn raw | 6.6× | >1 = tổng hợp + liên kết SINH THÊM trang |
| Nguồn trích dẫn / trang | 1.4 | mật độ truy nguồn (MOC ít nguồn là bt) |
| Tái sử dụng (trang có link) | 99.3% | hiệu quả: % trang không cô lập |

> **Cân bằng:** người thả **69 nguồn** (chi phí nhập, trả 1 lần) → nhận **455
> trang** liên kết chặt (**99.3%** tái dùng). Tỷ lệ 6.6× cho thấy
> biên dịch không chỉ nén mà còn TỔNG HỢP thêm (trang concept/MOC nối các nguồn rời). So sánh cỗ
> máy A1 (tra-cứu-lại) vs A2 (biên-dịch) trên chi phí máy + quy mô: `docs/eval/report.md`
> (`sb eval qa --full`).

## Cách đo
- **Tái sử dụng**: % trang có ≥1 `[[wikilink]]` nối tới/từ trang wiki khác (không cô lập).
- **Recall@5**: với mỗi trang, query bằng ~10 từ trong nội dung → trang đó có nằm trong top-5
  hybrid search (BM25+cosine) không. Đo trên chính wiki, không cần nhãn ngoài.
- **Latency**: trung vị thời gian 1 query (đã có embedding cache).

> ⚠️ **Recall@5 là self-test trên nội dung-trang-sạch → con số LẠC QUAN.** Nó query trang bằng
> chính chữ của trang nên gần như luôn cao. Trên dữ liệu thật lộn xộn (ghi chú họp, transcript
> đầy từ đệm, code) recall thực sẽ thấp hơn (~70–80%). Hai van để vá: ingest mặc định WiCER
> (2-phase extract→compile + probe→pin→recompile; `--no-verify`/`--one-shot` để tắt), và
> `wiki lint` tìm lỗ hổng. Embedder mặc định EmbeddingGemma-300M đã đa ngữ
> (Việt/Nhật/Anh) — không cần đổi; nếu cần nhanh hơn ~20% đổi `SB_EMBEDDING_MODEL` sang mpnet.

## Chi phí token
Đo lường + search + lint = **0 token**. Chỉ `ingest` gọi LLM; ledger bỏ qua nguồn chưa đổi.

> Kiểm chứng "thông tin dư thừa làm kém đi": xem `docs/noise-verification.md`.
