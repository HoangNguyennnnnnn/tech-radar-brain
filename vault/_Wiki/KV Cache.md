---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# KV Cache

Trong kiến trúc [[Transformer (deep learning)]] của [[Large Language Model]], [[KV Cache]] (Key-Value Cache) là một cơ chế lưu trữ các cặp Key (K) và Value (V) đã được tính toán cho các token trước đó trong một chuỗi.

**Cơ chế hoạt động:**
Khi một token mới được xử lý trong quá trình suy luận (inference), đặc biệt là trong quá trình giải mã (decoding) khi mô hình tạo ra các token đầu ra tuần tự, thay vì tính toán lại các Key và Value cho tất cả các token trước đó trong chuỗi, mô hình có thể truy xuất chúng từ [[KV Cache]]. Điều này giúp:
*   **Tăng tốc độ suy luận:** Giảm đáng kể số lượng phép tính cần thiết cho mỗi token mới.
*   **Giảm chi phí tính toán:** Tránh lặp lại các phép tính attention cho các token đã xử lý.

**Ứng dụng trong LLM Wiki và CAG:**
Trong các phương pháp như [[Full-context KV cache inference]] và [[Cache-Augmented Generation (CAG)]], toàn bộ tri thức được tải vào ngữ cảnh một lần (giai đoạn "prefill"), và các trạng thái [[KV Cache]] kết quả được lưu trữ. Các truy vấn tiếp theo có thể được phục vụ bằng cách sử dụng [[KV Cache]] đã được điền sẵn này, mang lại độ trễ thấp và loại bỏ chi phí truy xuất.

**Tối ưu hóa và Quản lý:**
Việc quản lý [[KV Cache]] hiệu quả là rất quan trọng cho suy luận ngữ cảnh dài. Các kỹ thuật như [[KV Cache Optimization]] (ví dụ: PagedAttention, Quantized KV caches, Flash Attention) và [[KV Cache Sharing and Disaggregation]] (ví dụ: RadixAttention, Mooncake) được phát triển để tối ưu hóa việc sử dụng bộ nhớ và tốc độ tính toán của [[KV Cache]].

**Liên quan:** [[Transformer (deep learning)]], [[Large Language Model]], [[Full-context KV cache inference]], [[Cache-Augmented Generation (CAG)]], [[KV Cache Optimization]], [[KV Cache Sharing and Disaggregation]], [[LLM Serving]].

## Liên quan
- [[Knowledge base]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Kiến trúc Transformer]]