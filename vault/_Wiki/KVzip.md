---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# KVzip

[[KVzip]] là một phương pháp [[Nén KV Cache]] được thiết kế để giảm dung lượng bộ nhớ của [[KV Cache]].

**Hạn chế:**
Một trong những hạn chế chính của [[KVzip]] là nó phân bổ ngân sách loại bỏ (eviction budgets) không đồng đều trên các attention head và layer. Do đó, [[KVzip]] không thể giảm chiều dài chuỗi (sequence-length dimension) của [[KV Cache]]. Thay vào đó, nó che các vị trí bị loại bỏ trong tính toán attention, làm mất đi lợi ích về bộ nhớ và thông lượng của các công cụ paged-attention hiện đại. Điều này khiến nó khó tích hợp với các công cụ suy luận hiện đại như vLLM hoặc SGLang.

**Liên kết:**
*   [[Nén KV Cache]]
*   [[KV Cache]]
*   [[LCLM (Latent Context Language Models)]]

## Liên quan
- [[Attention Matching (KV Cache Compression)]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[Cartridges (KV Cache Compression)]]
- [[SnapKV]]