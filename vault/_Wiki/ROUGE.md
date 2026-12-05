---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
summary: Họ metric đánh giá tự động theo mức trùng lặp chuỗi và n-gram giữa văn bản
  mô hình sinh ra và văn bản tham chiếu.
aliases:
- ROUGE Metric
- Recall-Oriented Understudy for Gisting Evaluation
---

# ROUGE

**ROUGE** (Recall-Oriented Understudy for Gisting Evaluation) là tập hợp các số liệu đánh giá tự động dựa trên sự trùng lặp chuỗi và n-gram giữa văn bản do mô hình sinh ra và văn bản tham chiếu.

- **Loại thực thể:** Metric đánh giá (Evaluation Metric)
- **Tên gọi khác:** ROUGE Metric, Recall-Oriented Understudy for Gisting Evaluation

## Khái niệm và Các biến thể

Trong việc đánh giá các mô hình ngôn ngữ và hệ thống agent (chẳng hạn như [[A-MEM (Agentic Memory)]]), ROUGE thường được kết hợp với các chỉ số như [[BLEU]], [[METEOR]], [[F1 Score]] hoặc [[SBERT Similarity]] để đo lường độ chính xác của văn bản được tạo ra. Hai biến thể phổ biến gồm có:

### ROUGE-2
ROUGE-2 tính toán tỷ lệ trùng lặp bigram giữa văn bản sinh ra và văn bản tham chiếu. Phép đo này nhằm đánh giá sự mạch lạc của câu văn dựa trên trật tự từ cục bộ.

### ROUGE-L
ROUGE-L đo lường dãy con chung dài nhất (Longest Common Subsequence - LCS) giữa văn bản sinh ra và văn bản tham chiếu nhằm đánh giá sự trôi chảy cũng như mức độ khớp chuỗi tổng thể. Giá trị ROUGE-L được tính theo công thức:

\[
\text{ROUGE-L} = \frac{(1+\beta^{2})R_{l}P_{l}}{R_{l}+\beta^{2}P_{l}}
\]

Trong đó $R_{l}$ và $P_{l}$ lần lượt biểu thị độ bao phủ (recall) và độ chuẩn xác (precision) dựa trên LCS, còn hệ số $\beta$ được sử dụng để điều chỉnh trọng số giữa hai thành phần này.

## So sánh các biến thể ROUGE

| Biến thể | Cơ chế đo lường | Mục tiêu đánh giá | Công thức tính |
| :--- | :--- | :--- | :--- |
| **ROUGE-2** | Tỷ lệ trùng lặp bigram giữa văn bản sinh ra và văn bản tham chiếu | Sự mạch lạc dựa trên trật tự từ cục bộ | Dựa trên tần suất trùng lặp n-gram ($n=2$) |
| **ROUGE-L** | Dãy con chung dài nhất (LCS) giữa văn bản sinh ra và văn bản tham chiếu | Sự trôi chảy và mức độ khớp chuỗi | $\text{ROUGE-L}=\frac{(1+\beta^{2})R_{l}P_{l}}{R_{l}+\beta^{2}P_{l}}$ |