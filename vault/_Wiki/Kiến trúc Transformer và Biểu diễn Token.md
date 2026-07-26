---
source_count: 1
sources:
- '[[Transformer_deep_learning|Transformer deep learning]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# Kiến trúc Transformer và Biểu diễn Token

- **Type**: Kiến trúc Mạng Nơ-ron / Nền tảng Deep Learning
- **Summary**: Tổng quan về [[Kiến trúc Transformer]] dựa trên cơ chế [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]] và phương pháp chuyển đổi văn bản thành vector thông qua embedding và mã hóa vị trí.
- **Aliases**: [[Kiến trúc Transformer|Transformer Architecture]], [[Kiến trúc Transformer]], [[Transformer (deep learning)]]

## Cơ chế Hoạt động và Biểu diễn Văn bản
[[Kiến trúc Transformer]] thuộc về một họ [[Kiến trúc và Lịch sử Tiến hóa Transformer]] (hoặc Kiến trúc và Tối ưu hóa Mô hình Hỗn hợp Chuyên gia (MoE)) được xây dựng cốt lõi dựa trên cơ chế chú ý đa đầu (multi-head attention mechanism). Trong các mô hình này, văn bản đầu vào không được xử lý trực tiếp mà trước hết trải qua quá trình [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]], nơi văn bản được chuyển đổi thành các biểu diễn số học gọi là token.

Mỗi token riêng lẻ tiếp tục được chuyển hóa thành một vector thông qua phép tra cứu từ bảng nhúng từ (word embedding table). Do bản chất của cơ chế attention là bất biến thứ tự, hệ thống cần tích hợp thông tin vị trí. Cụ thể, các biến thể trong [[Kiến trúc Transformer]] tiến hành tiêm thông tin vị trí thông qua các phương pháp mã hóa vị trí cố định (positional encodings) hoặc nhúng vị trí học được (learned positional [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]), đảm bảo thứ tự của token có thể ảnh hưởng trực tiếp đến đầu ra của mạng [[Transformer (deep learning)]].

## Liên kết và Tham chiếu SOTA
- [[Kiến trúc Transformer]]
- [[Transformer (deep learning)]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]]

## Liên quan
- [[Attention Is All You Need]]
- [[Encoder-decoder compressor]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]