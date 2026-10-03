---
type: concept
source_count: 1
sources:
- 2026-07-23_260507068_WiCER
status: draft
tags:
- type/concept
updated: '2026-10-03'
summary: Các kỹ thuật chia sẻ, kết hợp và phân phối KV Cache trên nhiều yêu cầu và
  máy móc nhằm tối ưu hóa tài nguyên và hiệu suất cho LLM Serving.
aliases: []
---

# KV Cache Sharing and Disaggregation

KV Cache Sharing and Disaggregation là các hệ thống và kỹ thuật cho phép chia sẻ, kết hợp và phân phối [[KV Cache]] trên nhiều yêu cầu (requests) và máy móc (machines) để tối ưu hóa việc sử dụng tài nguyên và hiệu suất trong môi trường phục vụ [[Large Language Model]] ([[LLM Serving]]).

**Mục tiêu:**
Các kỹ thuật này nhằm mục đích cải thiện hiệu quả sử dụng bộ nhớ, giảm độ trễ và tăng thông lượng (throughput) cho các hệ thống [[LLM Serving|phục vụ LLM]], đặc biệt khi xử lý nhiều yêu cầu đồng thời hoặc các yêu cầu có ngữ cảnh tương tự.

**Các phương pháp nổi bật:**
*   **RadixAttention (Zheng et al. [2024b]):** Cho phép tái sử dụng [[KV Cache]] nhận biết tiền tố (prefix-aware reuse), nghĩa là các yêu cầu có cùng tiền tố (ví dụ: cùng một prompt ban đầu) có thể chia sẻ phần [[KV Cache]] chung đã được tính toán.
*   **Mooncake (Qin et al. [2025]):** Cung cấp phân tách theo tầng (tiered disaggregation) của [[KV Cache]], cho phép lưu trữ và quản lý cache linh hoạt hơn trên các cấp độ bộ nhớ khác nhau.
*   **CacheBlend (Yao et al. [2025]):** Cho phép kết hợp [[KV Cache]] không theo tiền tố (non-prefix cache composition), tăng cường khả năng tái sử dụng cache ngay cả khi các yêu cầu không có cùng tiền tố chính xác.
*   **CacheGen (Liu et al. [2024b]):** Tập trung vào streaming nén của [[KV Cache]].
*   **ChunkAttention (Ye etal. [2024]):** Hỗ trợ chia sẻ tiền tố tại thời gian chạy (runtime prefix sharing).
*   **Prompt Cache (Gim et al. [2024]):** Cung cấp các trạng thái [[Attention Mechanism|attention]] có thể tái sử dụng.
*   **RAPTOR (Sarthi et al. [2024]):** Xây dựng cây tài liệu phân cấp (hierarchical document trees) mà có thể ánh xạ tự nhiên tới các phân đoạn cache được tổ chức theo chủ đề, hỗ trợ việc quản lý và truy xuất cache hiệu quả.

**Liên quan:** [[KV Cache]], [[KV Cache Optimization]], [[Large Language Model]], [[LLM Serving]].

## Liên quan
- [[PagedAttention]]
- [[In praise of memcached blog post]]
- [[Memcached]]
- [[Embedding Cache]]
- [[SnapKV]]
- [[vLLM]]
- [[Nén ngữ cảnh end-to-end]]
- [[Attention Matching (KV Cache Compression)]]
- [[Cartridges (KV Cache Compression)]]
- [[KVzip]]
- [[Nén KV Cache]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Lost in the Middle Problem]]
- [[Cache-Augmented Generation (CAG)]]
- [[Full-context KV cache inference]]