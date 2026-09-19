---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Framework suy luận hiệu suất cao cho LLM, tối ưu hóa khả năng mở rộng và tương thích tốt với các phương pháp nén soft-token như LCLMs."
aliases: []
---

# SGLang

SGLang là một framework suy luận hiệu suất cao khác dành cho [[Large Language Model]]s, tương tự như [[vLLM]], tập trung vào việc tối ưu hóa hiệu quả và khả năng mở rộng.

**Tương thích với nén ngữ cảnh:**
Giống như [[vLLM]], SGLang gặp khó khăn trong việc tích hợp với nhiều phương pháp [[Nén KV Cache]] truyền thống. Các phương pháp này thường không thể tận dụng đầy đủ các tối ưu hóa của SGLang vì chúng không giảm được kích thước thực tế của [[KV Cache]] mà chỉ che đi các phần bị loại bỏ.

Ngược lại, các phương pháp [[Nén soft-token]] như [[Latent Context Language Models (LCLMs)]] được thiết kế để hoàn toàn tương thích với các engine như SGLang, cho phép các [[Large Language Model]] xử lý ngữ cảnh dài một cách hiệu quả mà không ảnh hưởng đến hiệu suất của engine suy luận.

## Liên quan
- [[LangChain]]
- [[GraphRAG]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Long-Context Language Model Inference]]
- [[KV Cache Optimization]]