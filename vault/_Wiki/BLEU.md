---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
aliases:
- BLEU Score
- Chỉ số BLEU
summary: Thang đo đánh giá văn bản sinh ra theo mức trùng khớp n-gram từ vựng với
  văn bản tham chiếu; A-MEM dùng biến thể BLEU-1 (unigram).
---

# BLEU

Hệ thống thang đo đánh giá văn bản sinh ra dựa trên mức độ trùng khớp từ vựng với văn bản tham chiếu chuẩn.

## Tổng quan và Biến thể BLEU-1

Chỉ số BLEU-1 được sử dụng để đánh giá độ chính xác từ vựng thông qua các unigram trùng khớp giữa câu trả lời sinh ra của mô hình và văn bản tham chiếu.

## Công thức Toán học

Chỉ số BLEU-1 được tính toán dựa trên biểu thức sau:

\[
\text{BLEU-1}=BP\cdot\exp\left(\sum_{n=1}^{1} w_n \log p_n\right)
\]

Trong đó:
* $BP$ đại diện cho hệ số phạt độ dài (Brevity Penalty).
* $p_n$ là độ chính xác của n-gram với giá trị $n=1$ (unigram).
* $w_n$ là trọng số tương ứng gán cho độ chính xác $p_n$ tại bước unigram ($n=1$).

## Liên quan
- [[METEOR]]