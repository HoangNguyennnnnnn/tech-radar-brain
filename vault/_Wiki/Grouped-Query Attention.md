---
source_count: 3
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
- 00_Inbox\2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn.md
- 00_Inbox\Transformer_deep_learning.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Biến thể của cơ chế attention trong Transformer giúp tối ưu hóa tài nguyên tính toán và bộ nhớ bằng cách chia sẻ K/V heads giữa nhiều query heads."
aliases: ["GQA"]
---

# Grouped-Query Attention

**Grouped-Query Attention (GQA)** là một biến thể của cơ chế attention trong kiến trúc [[Transformer (deep learning)]], được thiết kế để tối ưu hóa tài nguyên tính toán và bộ nhớ.

## Cơ chế hoạt động
Trong GQA, nhiều query heads sẽ chia sẻ chung một cặp K/V (Key/Value) head. Kỹ thuật này giúp giảm đáng kể kích thước của [[KV Cache]], từ đó tăng tốc độ suy luận (inference) và tiết kiệm bộ nhớ phần cứng.

## Số liệu cấu hình thực tế
*   **Llama 2 70B:** Sử dụng tỉ lệ 64 query heads vs 8 K/V heads.
*   **Mistral 7B:** Sử dụng tỉ lệ 32 query heads vs 8 K/V heads.

## Liên quan
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Transformer (deep learning)]]
- [[KV Cache]]

## Nguồn
- Sidwyn Koh (Path to Staff, 06/2026)