---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
summary: 'Thước đo tương đồng ngữ nghĩa giữa hai văn bản: cosine giữa hai sentence
  embedding do SBERT sinh ra.'
aliases:
- Sentence-BERT Similarity
- Độ tương đồng SBERT
---

# SBERT Similarity

**SBERT Similarity** (aliases: Sentence-BERT Similarity, Độ tương đồng SBERT) là một thước đo tương đồng ngữ nghĩa giữa hai văn bản thông qua biểu diễn vector câu (sentence embedding).

- **Loại thực thể:** Metric / Kỹ thuật đo lường (Entity)
- **Tóm tắt 1 dòng:** Thước đo định lượng mức độ tương đồng ngữ nghĩa giữa hai chuỗi văn bản bằng cách tính độ tương đồng cosin giữa các sentence embedding tạo bởi SBERT.

## Định nghĩa và Cơ chế Tính toán

SBERT Similarity được sử dụng nhằm mục đích đo lường mức độ tương đồng ngữ nghĩa giữa hai văn bản $x$ và $y$ thông qua sentence embedding sinh ra từ mô hình SBERT. 

Độ tương đồng này được tính toán dựa trên hàm [[Cosine similarity]] giữa hai vector biểu diễn tương ứng:

\[
\text{SBERT\_Similarity} = \cos(\text{SBERT}(x), \text{SBERT}(y))
\]

Trong đó:
- $x$ và $y$ là hai văn bản đầu vào cần so sánh.
- $\text{SBERT}(x)$ và $\text{SBERT}(y)$ lần lượt là các sentence embedding của từng văn bản.
- $\cos(\cdot, \cdot)$ biểu diễn phép đo tương đồng cosin giữa hai vector.

## Liên quan
- [[Similarity Search]]
- [[Sentence-BERT]]