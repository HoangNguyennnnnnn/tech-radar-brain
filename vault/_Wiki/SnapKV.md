---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Phương pháp nén KV Cache phụ thuộc vào prompt, giúp giảm dấu chân bộ nhớ nhưng hạn chế khả năng tái sử dụng cache trong hội thoại đa lượt."
aliases: []
---

# SnapKV

SnapKV là một phương pháp [[Nén KV Cache]] được biết đến, được thiết kế để giảm dấu chân bộ nhớ của [[KV Cache]].

**Đặc điểm:**
*   **Prompt-dependent:** SnapKV là một phương pháp phụ thuộc vào prompt (truy vấn), nghĩa là nó yêu cầu các cặp ngữ cảnh-prompt rõ ràng.
*   **Cache cụ thể cho truy vấn:** Kết quả là tạo ra các cache cụ thể cho từng truy vấn, điều này hạn chế khả năng tái sử dụng cache trong các cuộc hội thoại nhiều lượt.

**Hạn chế so với LCLM:**
Nghiên cứu về [[Latent Context Language Models (LCLMs)]] đã chỉ ra rằng các phương pháp phụ thuộc vào truy vấn như SnapKV có những hạn chế đáng kể về khả năng áp dụng trong các tình huống đa lượt. Ngược lại, các phương pháp [[Nén soft-token]] như LCLMs cung cấp một giải pháp tổng quát hơn, không phụ thuộc vào truy vấn và dễ dàng tích hợp hơn với các công cụ suy luận hiện đại.

## Liên quan
- [[Embedding Cache]]
- [[Cartridges (KV Cache Compression)]]
- [[Attention Matching (KV Cache Compression)]]
- [[KV Cache Sharing and Disaggregation]]
- [[KVzip]]