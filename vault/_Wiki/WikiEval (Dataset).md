---
aliases:
- WikiEval
- WikiEval Dataset
- explodinggradients/WikiEval
source_count: 1
sources:
- '[[2026-09-18_230915217_Ragas_Automated_Evaluation_RAG|arXiv:2309.15217 — Ragas
  paper]]'
status: draft
summary: Dataset đánh giá RAG gồm 50 bộ (question, context, answer) từ Wikipedia post-2022,
  annotated bởi người theo 3 chiều Faithfulness/Answer Relevance/Context Relevance.
  Dùng trong paper RAGAS.
tags:
- domain/ai
- domain/rag
- domain/evaluation
- domain/benchmark
type: entity
updated: 2026-09-18
---

# WikiEval (Dataset)

> **WikiEval** là dataset benchmark được tạo trong paper [[RAGAS (Retrieval Augmented Generation Assessment)|RAGAS]] (arXiv:2309.15217), dùng để đánh giá mức độ tương quan giữa metric tự động và human judgement trong hệ thống [[Retrieval Augmented Generation|RAG]].

## Thông tin chung

| Thuộc tính | Giá trị |
|---|---|
| **Số lượng** | 50 bộ (question, context, answer) |
| **Nguồn** | Trang Wikipedia về sự kiện từ đầu năm 2022 trở đi |
| **HuggingFace** | https://huggingface.co/datasets/explodinggradients/WikiEval |
| **Annotators** | 2 người, thông thạo tiếng Anh |
| **Chiều đánh giá** | Faithfulness, Answer Relevance, Context Relevance |

## Quy trình tạo dữ liệu

### Bước 1 — Chọn trang Wikipedia
- 50 trang về sự kiện **sau 2022** (ngoài training cutoff của mô hình)
- Ưu tiên trang có chỉnh sửa gần đây

### Bước 2 — Sinh câu hỏi
ChatGPT sinh câu hỏi từ introductory section của mỗi trang với yêu cầu:
- Trả lời được hoàn toàn từ context
- Chứa thông tin non-trivial
- Độ khó vừa phải
- Người thường hiểu được

### Bước 3 — Sinh câu trả lời
ChatGPT trả lời câu hỏi với introductory section làm context.

## Tạo cặp so sánh cho annotation

Mỗi chiều đánh giá được tạo cặp (cao / thấp) để annotator chọn:

| Chiều | Cách tạo candidate "thấp" |
|---|---|
| **Faithfulness** | ChatGPT trả lời **không có context** → dễ hallucinate hơn |
| **Answer Relevance** | ChatGPT trả lời **cố tình thiếu** (*"Answer the given question in an incomplete manner"*) |
| **Context Relevance** | Thêm câu từ back-link Wikipedia (liên quan nhưng ít cần thiết) |

## Độ đồng thuận annotator (Inter-Annotator Agreement)

| Chiều | Agreement |
|---|---|
| Faithfulness | **~95%** |
| Context Relevance | **~95%** |
| Answer Relevance | **~90%** |

Bất đồng được giải quyết qua thảo luận.

## Ý nghĩa

WikiEval là **dataset đầu tiên** cung cấp human judgement đa chiều cho việc đánh giá RAG (tại thời điểm xuất bản 2023). Giúp validate rằng các metric tự động của [[RAGAS (Retrieval Augmented Generation Assessment)|RAGAS]] tương quan cao với đánh giá của người.

## Liên quan

- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[Retrieval Augmented Generation]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[LLM-as-Judge Evaluation]]
- [[Hallucination (LLM)]]