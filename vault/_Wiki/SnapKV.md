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

# SnapKV

[[SnapKV]] là một phương pháp [[Nén KV Cache]] phụ thuộc vào prompt (query-dependent). Điều này có nghĩa là [[SnapKV]] yêu cầu các cặp ngữ cảnh-truy vấn rõ ràng và tạo ra các cache cụ thể cho từng truy vấn.

**Hạn chế:**
Tính chất phụ thuộc vào truy vấn của [[SnapKV]] hạn chế khả năng tái sử dụng cache qua nhiều lượt (multi-turn applicability), khiến nó kém hiệu quả hơn trong các cuộc hội thoại hoặc tác vụ tác tử (agentic tasks) dài hơi.

**Liên kết:**
*   [[Nén KV Cache]]
*   [[LCLM (Latent Context Language Models)]]

## Liên quan
- [[KV Cache]]
- [[KV Cache Optimization]]
- [[KVzip]]