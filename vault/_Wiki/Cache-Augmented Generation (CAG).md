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

# Cache-Augmented Generation (CAG)

[[Cache-Augmented Generation (CAG)]] là một khái niệm được Chan et al. [2025] hình thức hóa, mô tả một phương pháp trong đó toàn bộ tri thức liên quan được tải trước (preload) vào ngữ cảnh của [[Large Language Model]] và các trạng thái [[KV Cache]] kết quả được lưu trữ.

**Mục tiêu:**
Mục tiêu chính của CAG là loại bỏ hoàn toàn chi phí truy xuất (retrieval overhead) và rủi ro lỗi truy xuất (retrieval failure) bằng cách đảm bảo rằng tất cả tri thức cần thiết luôn có sẵn trong ngữ cảnh của mô hình tại thời điểm suy luận.

**Mối quan hệ với LLM Wiki:**
CAG thể hiện một trực giác tương tự như [[LLM Wiki Pattern by Andrej Karpathy]] của Karpathy, nơi tri thức được biên dịch một lần và duy trì, thay vì được suy ra lại trên mỗi truy vấn. [[Full-context KV cache inference]] là một triển khai thực tế của CAG.

**Thách thức:**
Mặc dù CAG giải quyết vấn đề lỗi truy xuất, nó vẫn kế thừa một số thách thức cố hữu của việc sử dụng ngữ cảnh dài:
*   **[[Lost in the Middle Problem]]**: Khi số lượng tài liệu trong ngữ cảnh trở nên quá lớn, LLM có thể gặp khó khăn trong việc truy xuất thông tin quan trọng nằm ở giữa.
*   **[[Attention Dilution]]**: Sự chú ý của mô hình có thể bị pha loãng trên một lượng lớn token, làm giảm khả năng tập trung vào các chi tiết quan trọng.
*   **[[Information Loss (Compilation)]]**: Nếu tri thức không được biên dịch hiệu quả từ các nguồn thô, thông tin quan trọng có thể bị mất trước khi được đưa vào ngữ cảnh.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Full-context KV cache inference]], [[KV Cache]], [[Retrieval Augmented Generation]], [[Lost in the Middle Problem]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Large Language Model]].

## Liên quan
- [[Multi-hop Question Answering (QA)]]
- [[Chain-of-Verification (CoVe)]]
- [[Modular RAG]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]