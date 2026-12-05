---
type: concept
source_count: 1
sources:
- 2026-07-23_260609659_LCLM-ContextCompression
status: draft
tags:
- type/concept
updated: '2026-12-06'
summary: Quá trình thực thi LLM với ngữ cảnh dài, đối mặt với thách thức về KV Cache
  và vấn đề Lost in the Middle.
aliases:
- Long-Context LLM Inference
---

# Long-Context Language Model Inference

Long-Context Language Model Inference là quá trình chạy các [[Large Language Model]] với các ngữ cảnh đầu vào rất dài. Khả năng này rất quan trọng để thực hiện các tác vụ như phân tích tài liệu dài, tham gia vào các cuộc hội thoại nhiều lượt, và thực hiện các tác vụ long-horizon agents.

**Thách thức:**
*   **Nút thắt cổ chai bộ nhớ:** Đây là thách thức chính, do [[KV Cache]] tăng kích thước theo độ dài ngữ cảnh, dẫn đến hạn chế về bộ nhớ và độ trễ.
*   **Sử dụng thông tin không đáng tin cậy:** Ngay cả khi đầu vào nằm trong cửa sổ ngữ cảnh tối đa của mô hình, các mô hình thường gặp khó khăn trong việc sử dụng thông tin được phân phối đáng tin cậy trên các ngữ cảnh dài (vấn đề [[Lost in the Middle Problem]]).
*   **Quản lý ngữ cảnh và bộ nhớ:** Đã trở thành những thách thức hệ thống và mô hình hóa quan trọng để triển khai các hệ thống [[Large Language Model]] dài hạn.

**Giải pháp:**
Để giải quyết những thách thức này, các phương pháp [[Nén ngữ cảnh end-to-end]] đã xuất hiện, bao gồm:
*   [[Nén KV Cache]]: Trực tiếp giảm kích thước của [[KV Cache]].
*   [[Nén soft-token]]: Mã hóa ngữ cảnh dài thành một chuỗi nhúng ngắn hơn (ví dụ: [[LCLM (Latent Context Language Models)]]).

Các giải pháp này nhằm mục đích cải thiện hiệu quả và khả năng của [[Large Language Model]]s trong việc xử lý các ngữ cảnh dài, vượt qua các hạn chế của [[Full-context KV cache inference]].

## Liên quan
- [[LLM Serving]]
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]
- [[Runtime Context Management (agent tìm kiếm dài hơi)]]
- [[PagedAttention]]
- [[Embedding Cache]]
- [[Prompt engineering]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Amortized Compression]]
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]
- [[Retrieval Augmented Generation]]
- [[Prompt Bloat]]
- [[Frontier LLMs]]
- [[LangChain]]
- [[SGLang]]
- [[vLLM]]
- [[Qwen3-4B-Instruct-2507]]
- [[Kiến trúc tìm kiếm (Architecture Search)]]
- [[Pooling method (LCLM)]]
- [[LCLM (Latent Context Language Models)]]
- [[KV Cache Optimization]]
- [[Context Bottleneck]]
- [[Latent token]]
- [[Agentic System with Latent Context]]