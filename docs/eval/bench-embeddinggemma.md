# A/B EmbeddingGemma-300M — embedder đa ngữ CPU (int8 ONNX) — MẶC ĐỊNH từ 2026-07-21

> 2026-07-21 · so với mpnet (cũ) + Qwen3-0.6B (opt-in). Đo Anh (Hotpot) + Nhật (JSQuAD),
> `sb eval bench` loader + BM25/hybrid y hệt prod. onnxruntime chạy `sentence_embedding`
> (pipeline gốc: mean-pool → 2 Dense Matryoshka → normalize đã bake trong ONNX). Bảng dưới đo với
> prompt asym (`task: search result | query:` ↔ `title: none | text:`); **cấu hình TRIỂN KHAI dùng
> KHÔNG prompt** (đối xứng) — xem §Độ nhạy prompt: 'none' ngang/hơn asym nên chọn cho gọn (query≡doc,
> 0 đổi call-site, không có bẫy prompt-mismatch degrade âm thầm).
> Model: `onnx-community/embeddinggemma-300m-ONNX` file `model_quantized.onnx` (int8), Apache/Gemma, $0.

> **Kiểm chứng parity:** `bm25` trong harness này = bench-public.md **khớp tuyệt đối**
> (Hotpot 80.0/71.0/0.862; JSQuAD 89.5/97.0/0.928) → chỉ khác duy nhất embedder, số so được.

## HotpotQA (EN, đa-hop) — 200 câu · 1991 docs

| Arm | mpnet | Qwen3-0.6B | **Gemma 768d** | Gemma 256d (Matryoshka) |
|---|---|---|---|---|
| dense hit@1 | 74.5% | 83.0% | **91.0%** | 88.5% |
| dense recall@5 | 69.8% | 78.8% | **86.5%** | 85.5% |
| dense MRR@10 | 0.830 | 0.897 | **0.948** | 0.932 |
| hybrid-prod hit@1 | 81.0% | 85.0% | **87.0%** | 85.5% |
| hybrid-prod recall@5 | 77.0% | 77.5% | **80.8%** | 80.5% |
| hybrid-prod MRR@10 | 0.884 | 0.901 | **0.920** | 0.911 |

## JSQuAD-ja (Tiếng Nhật) — 200 câu · 51 docs

| Arm | mpnet | Qwen3-0.6B | **Gemma 768d** | Gemma 256d (Matryoshka) |
|---|---|---|---|---|
| dense hit@1 | 51.5% | 66.5% | **74.0%** | 72.5% |
| dense recall@5 | 83.5% | 87.5% | **95.0%** | 92.5% |
| dense MRR@10 | 0.638 | 0.751 | **0.833** | 0.816 |
| hybrid-prod hit@1 | 91.0% | 90.5% | 91.5% | **92.5%** |
| hybrid-prod recall@5 | 96.5% | 97.5% | **98.0%** | **98.0%** |
| hybrid-prod MRR@10 | 0.934 | 0.934 | 0.942 | **0.947** |

## Tốc độ CPU (đo SẠCH, cùng máy, 300 đoạn Hotpot ~595 ký tự, batch 16)

| Model | docs/s | so mpnet | Ghi chú |
|---|---|---|---|
| mpnet 768d (fp32) | 3.2 | 1.00× | mặc định CŨ (nay opt-in) |
| **EmbeddingGemma int8** | **2.6** | **0.81×** | chậm hơn ~20% |
| Qwen3-0.6B uint8 | ~0.9 | ~0.29× | (bench-qwen3: 3.5× chậm) |

> ⚠️ Probe ban đầu báo "13.4 docs/s / nhanh hơn mpnet" là **sai lệch do dùng câu ngắn ~30 ký tự**;
> trên đoạn văn thật Gemma **chậm hơn mpnet ~20%**. Nhưng vẫn **~2.8× nhanh hơn Qwen3** → thực tế
> CPU hơn hẳn Qwen3. Chi phí chậm nằm ở khâu **embed tài liệu (1 lần, có cache)**, KHÔNG ở mỗi câu
> hỏi (query ngắn + doc đã cache) → độ trễ trả lời gần như không đổi.

## Độ nhạy prompt — vì sao TRIỂN KHAI dùng 'none' (không prompt)

EmbeddingGemma "chuẩn" dùng prompt asym (query khác doc). Đo 3 mode để chọn thiết kế tích hợp
đơn giản-mà-đúng nhất (JA n=200 · EN Hotpot n=100):

| Mode | JA dense h@1 | JA hybrid | EN dense h@1 | EN dense r@5 | EN hybrid |
|---|---|---|---|---|---|
| asym (query\|doc) | 74.0 | 91.5 / 98.0 | 92.0 | 89.5 | 90.0 / 83.0 |
| doc-both (D cho cả query) | 69.5 | 91.5 / 98.0 | 86.0 | 85.5 | 89.0 / 83.5 |
| **none (KHÔNG prompt)** | **75.5** | 91.5 / 98.0 | 91.0 | **91.0** | 87.0 / 83.5 |

- **'none' ngang/hơn asym** (JA dense 75.5>74.0; EN dense r@5 91.0>89.5); **hybrid gần như bất biến**
  qua mọi mode (BM25 làm mượt). `doc-both` mới là tệ (đừng dùng doc-prompt cho query).
- → triển khai **KHÔNG prompt, đối xứng** (query≡doc): `embed()` giữ nguyên chữ ký, **0 thay đổi
  call-site, 0 vỡ mock test**, và tránh hẳn bẫy prompt-mismatch degrade âm thầm. Chất vẫn đè bẹp mpnet.

## Kết luận (đánh đổi giá / CPU / tốc độ)

- **Chất lượng: THẮNG rõ ràng cả 2 ngữ, cả dense lẫn hybrid** — encoder tốt nhất đã đo.
  - Dense vá đúng điểm yếu cũ: EN 74.5→**91.0** hit@1 (+16.5pp), JA 51.5→**74.0** (+22.5pp) — vượt cả Qwen3.
  - Khác Qwen3 (chỉ nâng dense, hybrid hoà): Gemma **nâng luôn hybrid** cả 2 ngữ (EN 81→87, JA recall 96.5→98.0).
- **Giá: $0** (Apache/Gemma, chạy local, ONNX int8 ~200MB — nhẹ hơn Qwen3 639MB).
- **CPU/tốc độ: chậm hơn mpnet ~20% khi embed tài liệu** (2.6 vs 3.2 docs/s) — chi phí 1-lần lúc ingest,
  có cache; query-time gần như không đổi. Rẻ hơn NHIỀU so Qwen3 (3.5× chậm).
- **Matryoshka-256: gần như miễn phí về chất** — cắt vector 768→256 (cache/cosine nhỏ 3×), JA thậm chí
  *nhỉnh hơn* 768d ở hybrid; EN mất ~2pp nhưng vẫn vượt xa mpnet. → đòn bẩy storage/tốc-độ query tốt.

**Đã TRIỂN KHAI làm mặc định (2026-07-21).** Đây là embedder đầu tiên cải thiện ĐỒNG THỜI Anh + Nhật,
dense + hybrid, mà chỉ trả giá ~20% tốc-độ-ingest (không phải 3.5× như Qwen3). Cài đặt:
- `embeddings._gemma_embed`: onnxruntime chạy thẳng ONNX int8, lấy output `sentence_embedding`
  (fastembed lấy nhầm `last_hidden_state`); tokenize bằng `tokenizers` (BOS sẵn trong tokenizer.json,
  **khớp `transformers` từng token** — không cần thêm dep). Không prompt (đối xứng).
- `config.embedding_model` + `.env`/`.env.example` = `onnx-community/embeddinggemma-300m-ONNX`;
  `scripts/fetch_embed_model.py` tải sẵn; cache ghim `.fastembed_cache/` (nightly cache cùng path).
- **Re-embed tự động:** `embed_cached` băm gồm tên model → đổi mặc định là cache miss → trang tự
  embed lại bằng Gemma ở lần search/ingest kế (đã kiểm chứng: `sb wiki search` trên vault trả đúng).
- Đổi ngược qua `SB_EMBEDDING_MODEL` (mpnet nhanh hơn ~20% / Qwen3 đa-hop EN).

> Caveat: dùng int8 (fp32 nhỉnh hơn chút về chất nhưng chậm hơn); tiếng Việt chưa đo lại vòng này
> (mpnet đã bm25-bão-hoà: hybrid 95.0 — dense Gemma dự kiến vẫn nâng nhưng hybrid gần trần).
