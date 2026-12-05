---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-05'
status: draft
source_count: 1
summary: Metric đo tương đồng giữa câu dự đoán và câu tham chiếu bằng gióng hàng unigram,
  có tính từ đồng nghĩa và diễn giải chứ không chỉ khớp chính xác.
aliases:
- Metric for Evaluation of Translation with Explicit ORdering
---

# METEOR

**METEOR (entity) – Metric for Evaluation of Translation with Explicit ORdering; còn gọi là Đánh giá độ tương đồng ngữ nghĩa**  

METEOR là một **metric** được thiết kế để đo lường mức độ tương đồng ngữ nghĩa giữa câu dự đoán và câu tham chiếu. Khác với các metric chỉ dựa trên việc khớp chính xác (exact match), METEOR mở rộng phạm vi đánh giá bằng cách **gióng hàng unigram** (từ đơn) và cho phép tính đến các **từ đồng nghĩa** cũng như các **diễn giải** (paraphrases).  

Công thức tính METEOR được biểu diễn dưới dạng  
\[
\text{METEOR}=F_{\text{mean}}\cdot(1-\text{Penalty}),
\]  
trong đó $F_{\text{mean}}$ là giá trị trung bình hàm F (harmonic mean) của precision và recall, còn $\text{Penalty}$ là hệ số phạt giảm điểm khi trật tự từ trong câu dự đoán không khớp với câu tham chiếu. Nhờ cơ chế này, METEOR cung cấp một thước đo **độ tương đồng ngữ nghĩa** chính xác hơn, phản ánh tốt hơn chất lượng bản dịch hoặc đầu ra của mô hình ngôn ngữ.

## Liên quan
- [[BLEU]]