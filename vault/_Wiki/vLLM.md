---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Engine suy luận hiệu suất cao cho Large Language Models, tối ưu hóa thông lượng và độ trễ thông qua kỹ thuật PagedAttention và quản lý KV Cache."
aliases: []
---

# vLLM

vLLM là một engine suy luận hiệu suất cao dành cho [[Large Language Model]]s, được thiết kế để tối ưu hóa thông lượng và độ trễ. Nó sử dụng các kỹ thuật như PagedAttention để quản lý [[KV Cache]] hiệu quả.

**Tương thích với nén ngữ cảnh:**
Nghiên cứu về [[Latent Context Language Models (LCLMs)]] đã chỉ ra rằng các phương pháp [[Nén KV Cache]] truyền thống thường khó tích hợp với các engine suy luận hiện đại như vLLM và [[SGLang]]. Điều này là do các phương pháp [[Nén KV Cache]] thường không thể giảm chiều dài chuỗi của [[KV Cache]] mà thay vào đó chỉ che các vị trí bị loại bỏ, làm mất đi lợi ích về bộ nhớ và thông lượng của các engine PagedAttention.

Ngược lại, các phương pháp [[Nén soft-token]] như [[Latent Context Language Models (LCLMs)]] hoàn toàn tương thích với vLLM, cho phép triển khai hiệu quả các mô hình ngôn ngữ lớn với ngữ cảnh dài.

## Liên quan
- [[Embedding Cache]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Long-Context Language Model Inference]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[Nén mô hình ngôn ngữ lớn]]