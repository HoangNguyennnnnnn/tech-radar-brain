---
type: concept
aliases:
- Embeddings
- EmbeddingGemma
- Embedding model
- Matryoshka
- toạ độ ý nghĩa
source_count: 0
sources: []
status: evergreen
summary: Biến chữ → vector 768 chiều (toạ độ ý nghĩa) bằng EmbeddingGemma-300M chạy
  thẳng onnxruntime; Matryoshka cắt 768→256 gần như không mất chất; cache ghim repo.
tags:
- type/concept
- project/algorithms
updated: '2026-10-03'
---

# Thuật toán — Embeddings (EmbeddingGemma)

**Embedding** biến một đoạn chữ thành một **vector 768 chiều** — "toạ độ ý nghĩa" để đo giống nhau bằng
[[Cosine similarity|cosine]]. Đây là nền dưới **mọi** việc so-nghĩa (search, link, dream). File: `embeddings.py`.
Model mặc định: **EmbeddingGemma-300M** (Google). Trang này giải thích cách nó chạy trong dự án + các quyết định
kỹ thuật quan trọng (dễ sai).

## 1. Vector "ý nghĩa" là gì

Một model đọc câu và trả **dãy 768 số**: đặt câu vào một điểm trên "bản đồ nghĩa" khổng lồ. **Gần nghĩa ⇒ gần
nhau** ([[Cosine similarity|cosine]] cao). Nhờ vậy "mô hình chú ý" và "[[Attention Mechanism|attention mechanism]]" nằm cạnh nhau dù khác mặt chữ — điều mà
[[Thuật toán — BM25|BM25]] (khớp chữ) không làm được.

## 2. Cách EmbeddingGemma tạo vector câu (3 bước bên trong)

Model không xuất thẳng "vector câu" ở lớp cuối. Phải đi qua:
1. **Mean-pool:** trung bình các vector token → 1 vector câu thô.
2. **2 lớp Dense Matryoshka:** biến đổi tuyến tính đã được "nướng" (baked) để vector 768 chiều có tính chất
   Matryoshka (§4).
3. **Normalize:** chuẩn hoá về độ dài 1 → [[Cosine similarity|cosine]] = tích vô hướng (nhanh).

> **Bẫy kỹ thuật (dự án đã tránh):** chạy qua thư viện `fastembed` sẽ lấy nhầm `last_hidden_state` (lớp ẩn cuối),
> KHÔNG phải `sentence_embedding` đã qua 3 bước trên. Nên dự án chạy **thẳng `onnxruntime`** để lấy đúng
> `sentence_embedding`. Tokenize bằng thư viện `tokenizers` (BOS đã có sẵn trong `tokenizer.json`, khớp transformers).

## 3. Không dùng "prompt" (query ≡ doc)

Nhiều embedder đòi thêm tiền tố khác nhau cho câu-hỏi vs tài-liệu (asymmetric). Đo độ nhạy cho thấy: **'none'
(không prompt) đối xứng — ngang hoặc hơn** kiểu asym query|doc. → dự án coi **query ≡ doc**, không thêm prompt →
đơn giản, 0 đổi call-site.

## 4. Matryoshka — cắt vector ngắn gần như không mất chất

**[[Matryoshka Representation Learning (MRL)]]:** huấn luyện sao cho **256 chiều ĐẦU** của vector 768 đã mang gần đủ thông
tin (như búp bê Nga lồng nhau). → có thể **cắt 768 → 256** để lưu/so nhanh **3×** mà chất lượng gần như không giảm.

## 5. Cache — hai tầng, và vì sao GHIM vào repo

- **Cache model** ghim vào `.fastembed_cache/` **trong repo** — KHÔNG để rơi về `%TEMP%`. Lý do: Windows dọn temp
  sẽ xoá `model.onnx` → tầng ngữ nghĩa **chết âm thầm** (mọi caller đều `except: pass` khi embedding lỗi → không ai báo).
- **Cache vector** (`embed_cached`): lưu vector theo **hash nội dung + tên model**. → chỉ embed đoạn MỚI/đổi (tránh
  O(n²)); đổi model thì **tự miss** (không tái dùng vector sai chiều của model khác).

## 6. Vì sao chọn EmbeddingGemma (A/B thật)

`docs/eval/bench-embeddinggemma.md`: Gemma-300M int8 **thắng cả mpnet lẫn Qwen3** ở EN và JA:
- dense EN **74.5 → 91.0** hit@1, JA **51.5 → 75.5** hit@1; nâng cả hybrid.
- Giá: chỉ **chậm ~20%** lúc embed tài liệu (1 lần, có cache); query-time không đổi.

**Đổi model qua `SB_EMBEDDING_MODEL`:** mpnet đa ngữ (nhanh hơn ~20%, chất kém hơn) · Qwen3-0.6B (đa-hop EN mạnh
nhưng **CPU 3.5× chậm** — `bench-qwen3.md`). Cache-key gồm tên model → đổi model tự re-embed, không lẫn vector khác chiều.

## 7. Giới hạn

- Vector là "nén" ý nghĩa → mất chi tiết tinh vi; tên riêng/mã chưa từng thấy khi train vẫn mù → phải trộn [[Thuật toán — BM25|BM25]].
- Chất lượng phụ thuộc model + ngôn ngữ; câu quá dài bị mean-pool làm loãng.

## 8. Nguồn (THẬT)

- **EmbeddingGemma** — Google, họ Gemma (`onnx-community/embeddinggemma-300m-ONNX`).
- **[[Matryoshka Representation Learning (MRL)]]** — Kusupati et al., arXiv **2205.13147** (2022).
- **Sentence embeddings / mean-pooling** — Reimers & Gurevych, *"[[Sentence-BERT]]"* (arXiv 1908.10084, 2019).

## Liên quan
- [[Embedding Cache]]
- [[Sentence-BERT]]
- [[Transformer (deep learning)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Cosine similarity]] · [[Vector Database]] · [[Semantic Search]] · [[Thuật toán — Hybrid Search]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]