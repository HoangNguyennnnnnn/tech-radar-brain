---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Full-context KV cache inference

Full-context KV cache inference là một phương pháp triển khai thực tế của [[LLM Wiki Pattern by Andrej Karpathy]] và [[Cache-Augmented Generation (CAG)]]. Thay vì truy xuất các đoạn tài liệu tại thời điểm truy vấn (như trong [[Retrieval Augmented Generation]]), phương pháp này tải toàn bộ bộ sưu tập tài liệu đã được biên dịch (curated document collection) vào cửa sổ ngữ cảnh (context window) của [[Large Language Model]] và duy trì các trạng thái [[KV Cache]] (ví dụ: thông qua tính năng prompt caching của `llama.cpp`).

**Ưu điểm:**
*   **Độ trễ thấp:** Các truy vấn tiếp theo được phục vụ dựa trên toàn bộ [[Knowledge base]] với độ trễ dưới giây (sub-second latency).
*   **Giảm rủi ro lỗi truy xuất:** Loại bỏ hoàn toàn rủi ro lỗi truy xuất (retrieval failure) và mất thông tin tại ranh giới đoạn (chunk-boundary information loss).
*   **Hiệu suất cao trên tri thức tuyển chọn:** Trên các tập tri thức được tuyển chọn như [[Policygenius (Corpus)]], nó vượt trội hơn [[Retrieval Augmented Generation]] về chất lượng (4.38 so với 4.08/5) và tốc độ (nhanh hơn 7.3 lần TTFT - Time To First Token).

**Nhược điểm và Thách thức:**
*   **[[Attention Dilution]]**: Khi số lượng tài liệu thô tăng lên (ví dụ: 80 tài liệu [[RepLiQA]] mỗi chủ đề), chất lượng của Full-context KV cache inference có thể suy giảm xuống dưới mức của [[Retrieval Augmented Generation]].
*   **[[Information Loss (Compilation)]]**: Nếu tài liệu thô được biên dịch mù quáng thành wiki, thông tin quan trọng có thể bị mất một cách thảm khốc, dẫn đến hiệu suất kém nghiêm trọng. Đây là vấn đề chính mà [[Compilation Gap]] và [[WiCER]] tìm cách giải quyết.
*   **[[Lost in the Middle Problem]]**: Phương pháp này kế thừa vấn đề "mất giữa" khi thông tin quan trọng nằm ở giữa một ngữ cảnh quá dài, khiến LLM khó truy xuất.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Cache-Augmented Generation (CAG)]], [[KV Cache]], [[Retrieval Augmented Generation]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Compilation Gap]], [[WiCER]], [[Lost in the Middle Problem]], [[Policygenius (Corpus)]], [[RepLiQA]], [[Large Language Model]], [[Prompt engineering]].

## Liên quan
- [[Embedding Cache]]
- [[Nén KV Cache]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Compiler]]
- [[KV Cache Sharing and Disaggregation]]