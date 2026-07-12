---
aliases:
- Transformer
source_count: 1
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
status: review
summary: Họ kiến trúc mạng nơ-ron dựa trên multi-head attention — nền của LLM hiện
  đại.
tags:
- type/concept
- domain/ai
type: concept
updated: 2026-06-22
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
- [[Large Language Model]]
- [[Semantic Search]] · [[Cosine similarity]]

## Nguồn
- [[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]
