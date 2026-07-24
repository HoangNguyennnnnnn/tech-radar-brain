---
aliases:
- Hermes
- AI Hermes
- Nous Research
source_count: 2
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|Hermes Agent README (GitHub)]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
summary: Hệ sinh thái mô hình + công cụ AI mã nguồn mở, không kiểm duyệt của Nous
  Research.
tags:
- type/entity
type: entity
updated: '2026-07-24'
---

# AI Hermes (Nous Research)

**AI Hermes** là hệ sinh thái mô hình + công cụ mã nguồn mở của **Nous Research** — sứ mệnh đưa
AI tiên tiến tới cộng đồng mở, không kiểm duyệt.

## 3 trụ cột
1. [[OpenHermes (Dataset)]] — dữ liệu tổng hợp (synthetic) nền tảng.
2. [[Hermes 3 (LLM)]] / **Hermes 4** — dòng [[Large Language Model|LLM]] fine-tune trên Llama 3.1. **Hermes 4** (8/2025,
   14B/70B/405B) thêm *hybrid reasoning* (`<think>`); Hermes 4.3 train phi tập trung qua mạng
   **Psyche** (trên base ByteDance Seed 36B).
3. [[Hermes Agent]] — agent tự trị tự cải thiện (2/2026).

## Liên quan
- [[Frontier LLMs]]
- [[LangChain]]
- [[LlamaIndex]]
- [[A-MEM (Agentic Memory)]]
- [[Llama 3.1 8B]]
- [[Applications of Network-free AI]]
- [[Network-free AI]]
- [[Symbolic AI]]
- [[Non-neural network AI]]
- [[Agentic RAG]]
- [[LLM Wiki App (lucasastorian)]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

## Cập nhật [2026-07-24]

[[Naive RAG]] là thế hệ đầu tiên của [[Retrieval Augmented Generation]], đại diện cho nền tảng ban đầu của kiến trúc này.

**Kiến trúc:**
Quy trình của Naive RAG là tuyến tính và đơn giản:
1.  **Index**: Tạo chỉ mục cho kho tài liệu.
2.  **Retrieve**: Truy xuất các đoạn văn (chunks) liên quan nhất đến truy vấn (query) của người dùng. Việc này thường dựa trên độ tương đồng [[Cosine similarity]] giữa embedding của truy vấn và các chunks.
3.  **Generate**: Đưa các chunks được truy xuất (D_q) cùng với truy vấn (q) vào một [[Large Language Model]] (LLM) để tạo ra câu trả lời (y). Công thức đơn giản là `y = LLM([D_q, q])`.

**Hạn chế:**
*   **Shallow query understanding**: Khả năng hiểu truy vấn còn hạn chế, không xử lý được các truy vấn phức tạp hoặc đa nghĩa.
*   **Retrieval noise**: Dễ bị nhiễu bởi các tài liệu không liên quan hoặc kém chất lượng được truy xuất.
*   **Rigid pipeline**: Quy trình cố định, thiếu linh hoạt để điều chỉnh hoặc tối ưu hóa các bước.

Sự phát triển từ [[Naive RAG]] đã dẫn đến các thế hệ [[Advanced RAG]] và [[Modular RAG]] nhằm khắc phục những hạn chế này.