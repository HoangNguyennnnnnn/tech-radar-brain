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

# Cartridges (KV Cache Compression)

[[Cartridges (KV Cache Compression)]] là một phương pháp [[Nén KV Cache]] nhằm dự đoán các truy vấn trong tương lai tại thời điểm nén. Phương pháp này chắt lọc một [[KV Cache]] có kích thước cố định cho mỗi corpus.

**Hạn chế:**
Mặc dù có khả năng dự đoán, [[Cartridges (KV Cache Compression)]] đi kèm với chi phí huấn luyện đáng kể cho mỗi corpus. Ví dụ, để tạo ra một cache chất lượng ICL (in-context learning) cho một mô hình 8B có thể mất khoảng 30 phút trên một node 8xH100. Chi phí này làm giảm tính thực tiễn của nó trong các ứng dụng quy mô lớn hoặc khi cần xử lý nhiều corpus khác nhau.

**Liên kết:**
*   [[Nén KV Cache]]
*   [[KV Cache]]
*   [[NVIDIA]] (H100)

## Liên quan
- [[KV Cache Sharing and Disaggregation]]
- [[Attention Matching (KV Cache Compression)]]
- [[KV Cache Optimization]]
- [[KVzip]]