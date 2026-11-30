---
type: concept
source_count: 1
sources:
- 2026-07-23_260507068_WiCER
status: draft
summary: Hiện tượng LLM khó truy xuất thông tin quan trọng nằm ở giữa ngữ cảnh dài,
  thường chỉ chú ý đến phần đầu hoặc cuối.
tags:
- type/concept
updated: '2026-11-30'
aliases:
- Lost in the Middle
---

# Lost in the Middle Problem

Lost in the Middle Problem là một hiện tượng được Liu et al. [2024a] mô tả, trong đó các [[Large Language Model]] gặp khó khăn trong việc [[Information retrieval|truy xuất thông tin]] quan trọng khi nó nằm ở giữa một ngữ cảnh dài. Mô hình có xu hướng chú ý nhiều hơn đến thông tin ở đầu hoặc cuối ngữ cảnh, bỏ qua các chi tiết quan trọng ở giữa.

**Bối cảnh:**
Vấn đề này đặc biệt liên quan đến các phương pháp như [[Cache-Augmented Generation (CAG)]] và [[Full-context KV cache inference]], nơi toàn bộ tri thức được tải vào ngữ cảnh của LLM. Mặc dù việc tải toàn bộ ngữ cảnh giúp loại bỏ lỗi truy xuất, nhưng nếu thông tin cần thiết bị "lạc giữa" một ngữ cảnh quá dài, mô hình vẫn có thể không sử dụng được nó một cách hiệu quả.

**Hậu quả:**
*   Giảm khả năng của LLM trong việc trả lời chính xác các câu hỏi dựa trên thông tin nằm ở giữa ngữ cảnh, ngay cả khi thông tin đó có mặt.
*   Làm suy yếu hiệu quả của việc mở rộng cửa sổ ngữ cảnh, vì việc tăng độ dài ngữ cảnh không nhất thiết dẫn đến việc sử dụng thông tin tốt hơn.

**Mối quan hệ với các vấn đề khác:**
Lost in the Middle Problem có thể kết hợp với [[Attention Dilution]] để làm giảm chất lượng phản hồi của LLM trong các ngữ cảnh dài, ngay cả khi không có [[Compilation Gap]] ban đầu.

**Liên quan:** [[Cache-Augmented Generation (CAG)]], [[Full-context KV cache inference]], [[Large Language Model]], [[Attention Dilution]].

## Liên quan
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]
- [[Latent Context Compilation]]
- [[Hallucination (LLM)]]
- [[Compilation Gap]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]