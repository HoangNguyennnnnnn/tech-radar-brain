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

# Nén KV Cache

[[Nén KV Cache]] là một nhóm các phương pháp nhằm giảm dung lượng bộ nhớ của các kích hoạt được lưu trong [[KV Cache]] bằng cách loại bỏ các mục nhập cache. Hầu hết các phương pháp này dựa vào các heuristic được thiết kế thủ công hoặc học được để chọn các mục nhập cần loại bỏ.

**Phân loại:**
*   **Prompt-agnostic methods:** Cắt bớt ngữ cảnh mà không cần biết về truy vấn (ví dụ: Kim et al., 2025; Devoto et al., 2025; Zweiger et al., 2026).
*   **Prompt-dependent methods:** Yêu cầu các cặp ngữ cảnh-truy vấn rõ ràng và tạo ra các cache cụ thể cho truy vấn, hạn chế khả năng áp dụng cho nhiều lượt (multi-turn) (ví dụ: [[SnapKV]]).
*   **Anticipatory methods:** Dự đoán các truy vấn trong tương lai tại thời điểm nén, ví dụ như [[Cartridges (KV Cache Compression)]] chắt lọc một [[KV Cache]] có kích thước cố định cho mỗi corpus.

**Hạn chế:**
Mặc dù được nghiên cứu kỹ lưỡng, các phương pháp [[Nén KV Cache]] không được áp dụng rộng rãi trong các công cụ suy luận như vLLM hay SGLang vì:
*   Nhiều phương pháp vẫn yêu cầu toàn bộ ngữ cảnh phải được prefill trước khi nén.
*   Một số yêu cầu thời gian hoặc bộ nhớ bổ sung đáng kể ngoài prefill ban đầu.
*   Các phương pháp như [[KVzip]] phân bổ ngân sách loại bỏ không đồng đều trên các attention head và layer, do đó không thể giảm chiều dài chuỗi của [[KV Cache]].
*   Các phương pháp này thường che các vị trí bị loại bỏ trong tính toán attention, làm mất đi lợi ích về bộ nhớ và thông lượng của các công cụ paged-attention.
*   Một số phương pháp yêu cầu các lượt prefill dài gấp hai đến ba lần đầu vào gốc.

**So sánh với [[Nén soft-token]]:**
Các phương pháp [[Nén soft-token]], như [[LCLM (Latent Context Language Models)]], hoàn toàn tương thích với các framework suy luận mã nguồn mở, không gặp phải các hạn chế trên.

**Các phương pháp cụ thể được đề cập:**
*   [[SnapKV]]
*   [[KVzip]]
*   [[Cartridges (KV Cache Compression)]]
*   [[Attention Matching (KV Cache Compression)]]

**Liên kết:**
*   [[KV Cache]]
*   [[KV Cache Optimization]]
*   [[Nén ngữ cảnh end-to-end]]
*   [[Nén soft-token]]
*   [[LCLM (Latent Context Language Models)]]
*   [[Context Bottleneck]]

## Liên quan
- [[Full-context KV cache inference]]
- [[Cache-Augmented Generation (CAG)]]
- [[KV Cache Sharing and Disaggregation]]