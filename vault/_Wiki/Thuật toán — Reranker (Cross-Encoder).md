---
aliases:
- Reranker
- Cross-Encoder
- Cross Encoder
- Chính xác cao
- re-rank
source_count: 2
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: evergreen
summary: Đọc kỹ lại top-20 bằng cross-encoder (đưa CẢ câu hỏi + trang vào một lượt)
  để xếp lại chính xác hơn; opt-in vì chậm + thiên tiếng Anh.
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-24'
---

**Reranker** là bước **tuỳ chọn** (opt-in) đọc kỹ lại vài kết quả đầu để xếp lại cho chuẩn hơn. File:
`embeddings.py` → `rerank()`, gắn hook trong `wiki.py` → `search()`. Trang này giải thích **khác biệt cốt lõi
bi-encoder ↔ cross-encoder** — chỗ nhiều người nhầm.

## 1. Hai kiểu chấm độ liên quan

| | Bi-encoder (dùng ở vòng đầu, [[Cosine similarity|cosine]]) | Cross-encoder (reranker) |
|---|---|---|
| Cách làm | Embed **câu hỏi và trang RIÊNG LẺ** thành 2 vector, rồi so [[Cosine similarity\|cosine]] | Ghép **[câu hỏi + trang] thành MỘT chuỗi**, đưa qua model một lượt, xuất 1 điểm liên quan |
| Nhanh? | **Rất nhanh** — vector trang tính sẵn 1 lần, mỗi query chỉ 1 phép nhân | **Chậm** — phải chạy model cho **từng cặp** (query, trang) |
| Chính xác? | Khá — nhưng bỏ sót liên quan gián tiếp (2 vector "gặp nhau" quá muộn) | **Cao hơn hẳn** — model được nhìn query và trang **cùng lúc**, các từ "chú ý" chéo nhau |

**Trực giác vì sao cross-encoder chuẩn hơn:** bi-encoder giống hai người mô tả một bức tranh **riêng** rồi so lời
mô tả; cross-encoder giống **cùng nhìn một lúc** rồi phán — bắt được những khớp tinh vi (từ này giải thích từ kia)
mà bản mô tả rời đã đánh mất.

## 2. Vì sao chỉ re-score TOP-20 (không phải tất cả)

Cross-encoder tốn ~1 lần chạy model / cặp. Chấm cả nghìn trang thì quá đắt. Nên chiến lược **hai tầng** (chuẩn
của IR hiện đại): (1) [[Thuật toán — Hybrid Search|hybrid]] nhanh lọc còn **top-20**; (2) cross-encoder đọc kỹ và
**xếp lại trong 20 cái đó**. Ta chấp nhận: nếu đáp án không lọt top-20 ở vòng đầu thì reranker không cứu được —
đổi lại chi phí có trần.

## 3. Cách gắn trong dự án

- Bật bằng **env `SB_RERANKER=1`** (toàn cục, CLI/MCP) **hoặc** tham số `rerank=True` truyền từ web — **toggle
  🎯 "Chính xác cao"** ở tab Trò chuyện. Thread qua `search → query_context → answer`, và cả `_traverse` khi kèm [[Thuật toán — Multi-hop & Bandit|Đa bước]].
- Model: `Xenova/ms-marco-MiniLM-L-6-v2` (~22M tham số, huấn luyện trên **MS MARCO**).
- **Van 0-khớp-chữ giữ nguyên**; **offline/thiếu model CE → giữ nguyên thứ tự hybrid** (không sập).

## 4. Số đo (vì sao đáng)

Trên **HotpotQA** (đa-hop, tiếng Anh): hybrid **81 → 91% hit@1**, **77 → 83.2% recall@5**, MRR 0.884 → 0.944
(`docs/eval/bench-rerank-hotpot.md`) — chạm đẳng SOTA **trên CPU, 0 GPU, 0 [[Vector Database|vector DB]]**.

## 5. Vì sao MẶC ĐỊNH TẮT (đánh đổi trung thực)

- **+2–4 giây/câu trên CPU** (phải chạy model cho 20 cặp văn dài).
- **CE MiniLM thiên tiếng Anh** → tiếng Việt/Nhật đã **bão hoà** (recall@5 ~97–100% ở vòng đầu) nên reranker gần
  như không thêm gì, chỉ thêm độ trễ. Golden vault thật: 80% = 80% (không hại, không lợi).
→ để **opt-in**: bật khi câu hỏi **tiếng Anh, đa-hop, cần chính xác cao**; tắt cho chat thường để giữ nhanh.

## 6. Nguồn (THẬT)

- **Cross-encoder re-ranking** — Nogueira & Cho, *"Passage Re-ranking with BERT"* (arXiv 1901.04085, 2019) —
  đặt nền cho monoBERT / cross-encoder rerank.
- **MS MARCO** — bộ dữ liệu ranking quy mô lớn (Bajaj et al., 2016) mà model được huấn luyện.
- Thư viện: cross-encoders của **sentence-transformers**; model chạy qua ONNX (`Xenova/…`).

## Liên quan
- [[Embedding Cache]]
- [[Corrective RAG]]
- [[Re-ranking (RAG)]]
- [[Thuật toán — BM25]]
- [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Semantic Search]]
- [[Thuật toán — Embeddings (EmbeddingGemma)]]
- [[Thuật toán — Hybrid Search]] · [[Cosine similarity]] · [[Thuật toán — Multi-hop & Bandit]] · [[Tool — Truy hồi (Search, Query, Ask)]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]
- [[RAPTOR (RAG)]]
- [[RAG-RL]]