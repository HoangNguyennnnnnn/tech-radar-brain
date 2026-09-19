---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Nhóm các phương pháp giảm bộ nhớ cho KV Cache bằng cách loại bỏ mục nhập hoặc huấn luyện cache nhỏ gọn, dù thường kém hiệu quả hơn nén soft-token."
aliases: []
---

# Nén KV Cache

Nén KV Cache là một nhóm các phương pháp nhằm giảm dấu chân bộ nhớ của [[KV Cache]] bằng cách loại bỏ các mục nhập cache hoặc huấn luyện một cache nhỏ gọn ngoại tuyến. Mặc dù là một lĩnh vực nghiên cứu được quan tâm, chúng có những hạn chế đáng kể so với [[Nén soft-token]] như [[Latent Context Language Models (LCLMs)]].

**Cơ chế:**
*   **Loại bỏ mục nhập:** Hầu hết các phương pháp dựa vào các heuristic được thiết kế thủ công hoặc học được để chọn các mục nhập cache cần loại bỏ.
*   **Cache nhỏ gọn:** Một số phương pháp chưng cất một [[KV Cache]] có kích thước cố định cho mỗi corpus (ví dụ: [[Cartridges (KV Cache Compression)]]).

**Các loại phương pháp:**
*   **Prompt-agnostic:** Cắt bớt ngữ cảnh mà không cần biết về truy vấn (ví dụ: Kim et al., 2025).
*   **Prompt-dependent:** Yêu cầu các cặp ngữ cảnh-truy vấn rõ ràng và tạo ra các cache cụ thể cho truy vấn, hạn chế khả năng tái sử dụng trong các cuộc hội thoại nhiều lượt (ví dụ: [[SnapKV]]).

**Hạn chế được nêu bật bởi nghiên cứu LCLM:**
*   **Yêu cầu prefill:** Nhiều phương pháp vẫn yêu cầu toàn bộ ngữ cảnh phải được prefill trước khi nén.
*   **Thời gian và bộ nhớ bổ sung:** Một số phương pháp yêu cầu thời gian hoặc bộ nhớ bổ sung đáng kể ngoài prefill ban đầu.
*   **Khó tích hợp:** Các phương pháp loại bỏ cache không đồng đều trên các attention head và layer (ví dụ: [[KVzip]]) khó tích hợp với các công cụ suy luận hiện đại như [[vLLM]] hoặc [[SGLang]]. Chúng không thể giảm chiều dài chuỗi của [[KV Cache]] mà thay vào đó chỉ che các vị trí bị loại bỏ trong tính toán attention, làm mất đi lợi ích về bộ nhớ và thông lượng của các engine paged-attention.
*   **Chi phí huấn luyện cao:** Một số phương pháp như [[Cartridges (KV Cache Compression)]] có chi phí huấn luyện đáng kể cho mỗi corpus.
*   **Prefill dài:** Một số phương pháp yêu cầu các lượt prefill dài gấp hai đến ba lần so với đầu vào gốc.

Ngược lại, các phương pháp [[Nén soft-token]] như [[Latent Context Language Models (LCLMs)]] hoàn toàn tương thích với các framework suy luận mã nguồn mở, giải quyết nhiều hạn chế này.

## Liên quan
- [[Kỹ thuật Nén KV Cache và Ngữ cảnh]]
- [[Memcached]]
- [[Embedding Cache]]
- [[Latent token]]
- [[Context Bottleneck]]
- [[Amortized Compression]]
- [[KV Cache Optimization]]