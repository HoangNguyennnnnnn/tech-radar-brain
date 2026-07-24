---
aliases:
- Transformer
source_count: 3
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
- 00_Inbox\2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn.md
- 00_Inbox\Transformer_deep_learning.md
status: review
summary: Họ kiến trúc mạng nơ-ron dựa trên multi-head attention — nền của LLM hiện
  đại.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# Transformer (deep learning)

**Transformer** là họ kiến trúc mạng nơ-ron dựa trên **multi-head attention**. Văn bản → **token**
→ mỗi token thành **vector** (tra bảng word embedding). Mỗi lớp, từng token được đặt vào ngữ cảnh
với các token khác trong context window qua attention song song — khuếch đại token quan trọng, giảm
token ít quan trọng. Vì self-attention bất biến với hoán vị, transformer chèn **thông tin vị trí**
(positional encoding) để thứ tự token có ý nghĩa.

## Vai trò trong dự án
Là kiến trúc nền của [[Large Language Model]] (dùng cho ingest/ask) **và** của model embedding —
sinh vector cho [[Semantic Search]] + [[Cosine similarity]] (auto-link, search, dream).

## Liên quan
- [[Context Bottleneck]]
- [[Non-neural network AI]]
- [[Multimodal AI]]
- [[Encoder-decoder compressor]]
- [[Non-neural network artificial intelligence]]
- [[Machine Learning]]
- [[Blockchain]]
- [[Large Language Model]]
- [[Semantic Search]] · [[Cosine similarity]]

## Nguồn
- Wikipedia: Transformer (deep learning)

## Cập nhật [2026-07-24]

Bài viết của Sidwyn Koh (Path to Staff, 06/2026) giải thích Transformer chi tiết cho Senior Engineers:

**Tại sao decoder-only thắng:**
1. Huấn luyện chỉ cần predict next token → không cần label, toàn bộ internet là training data
2. Objective phổ quát: mọi task quy về continuation
3. Encoder-decoder thêm cross-attention surface area → nhiều cách training fail hơn

**Grouped-Query Attention (GQA):** Nhiều query heads chia sẻ 1 K/V head → giảm [[KV Cache]]. Llama 2 70B: 64 query vs 8 K/V heads. Mistral 7B: 32 vs 8.

**FlashAttention** (Tri Dao, 2022): Dùng tiling để giữ tính toán trong SRAM, tránh round trips toới HBM. Kết quả chính xác, không xấp xỉ.

**MoE (Mixture of Experts):** Router điều hướng token tới top-k experts, chỉ kích hoạt một phần params. Mixtral 8x7B: 47B total, 13B active. DeepSeek-V3: 671B total, 37B active.

**FFN lưu trữ kiến thức:** Feed-Forward Network chiếm ~2/3 tổng params, có thể hoạt động như key-value memories (ví dụ: 'Paris is the capital of France').

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Transformer (deep learning) được mô tả chi tiết trong bài Wikipedia với lịch sử phát triển từ 2017 (Vaswani et al., 'Attention Is All You Need'). Kiến trúc bao gồm encoder-decoder với self-attention mechanism. Các biến thể hiện đại: GPT (decoder-only), BERT (encoder-only), T5 (encoder-decoder). Ứng dụng rộng trong NLP, [[Thị giác Máy tính|computer vision]] (ViT), và [[Multimodal AI|multimodal]] learning.