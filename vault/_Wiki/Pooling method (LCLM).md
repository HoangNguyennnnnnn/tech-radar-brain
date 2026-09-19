---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Thành phần kiến trúc trong LCLM giúp tổng hợp các trạng thái ẩn từ encoder thành các latent token đại diện cho ngữ cảnh đã nén."
aliases: []
---

# Pooling method (LCLM)

Pooling method (LCLM) là một thành phần kiến trúc quan trọng trong [[Latent Context Language Models (LCLMs)]]. Nó chịu trách nhiệm tổng hợp các trạng thái ẩn từ encoder thành các [[latent token]] (soft token) đại diện cho ngữ cảnh đã nén.

**Cơ chế:**
*   **Đầu vào:** Nhận các trạng thái ẩn cuối cùng (final hidden states) `h(i)` cho mỗi token đầu vào trong một cửa sổ encoder `wi`.
*   **Chức năng:** Tổng hợp các trạng thái ẩn này thành `Mi` [[latent token]] `z(i)`.
*   **Mục đích:** Giảm số lượng token từ `|wi|` xuống `Mi = ⌈|wi|/N⌉`, trong đó `N` là tỷ lệ nén.

**Vai trò trong LCLM:**
Pooling method (LCLM) là một phần không thể thiếu của kiến trúc [[encoder-decoder compressor]] của LCLM, cho phép encoder ánh xạ các khối token đầu vào thành một chuỗi nhúng liên tục ngắn hơn, hiệu quả hơn để bộ giải mã tiêu thụ. Việc lựa chọn và thiết kế phương pháp pooling tối ưu là một phần của quá trình [[Architecture Search (LCLM)]].

## Liên quan
- [[Latent Context Compilation]]
- [[Nghiên cứu Kiến trúc và Tối ưu hóa LCLM]]
- [[LCLM (Latent Context Language Models)]]
- [[Long-Context Language Model Inference]]
- [[Kiến trúc tìm kiếm (Architecture Search)]]
- [[Agentic System with Latent Context]]
- [[Encoder-decoder compressor]]