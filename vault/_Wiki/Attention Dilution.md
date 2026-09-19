---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
summary: Hiện tượng suy giảm chất lượng phản hồi của LLM khi cơ chế chú ý bị phân
  tán do cửa sổ ngữ cảnh chứa quá nhiều thông tin.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Pha loãng sự chú ý"]
---

# Attention Dilution

Attention Dilution là một hiện tượng xảy ra trong các [[Large Language Model]] khi cửa sổ ngữ cảnh (context window) chứa quá nhiều thông tin hoặc quá nhiều token. Trong tình huống này, cơ chế chú ý (attention mechanism) của mô hình phải phân bổ sự chú ý của nó trên một lượng lớn dữ liệu, làm cho sự chú ý trở nên "pha loãng" (diluted).

**Hậu quả:**
*   **Giảm khả năng tập trung:** Mô hình gặp khó khăn hơn trong việc xác định và tập trung vào các thông tin quan trọng nhất hoặc liên quan nhất trong ngữ cảnh để tạo ra câu trả lời chính xác.
*   **Giảm chất lượng phản hồi:** Ngay cả khi tất cả thông tin cần thiết đều có mặt trong ngữ cảnh, Attention Dilution có thể làm giảm chất lượng của câu trả lời được tạo ra.

**Bối cảnh trong LLM Wiki:**
Hiện tượng này đặc biệt liên quan đến các phương pháp như [[Full-context KV cache inference]] trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy]]. Mặc dù việc tải toàn bộ tri thức vào ngữ cảnh có thể hiệu quả với các tập dữ liệu nhỏ và được tuyển chọn (ví dụ: [[Policygenius (Corpus)]]), nhưng khi quy mô tăng lên (ví dụ: 80 [[Raw sources|tài liệu thô]] của [[RepLiQA]] mỗi chủ đề), Attention Dilution làm suy giảm chất lượng của [[Full-context KV cache inference]] xuống dưới mức của [[Retrieval Augmented Generation]].

**Liên quan:** [[Full-context KV cache inference]], [[LLM Wiki Pattern by Andrej Karpathy]], [[Large Language Model]], [[Retrieval Augmented Generation]], [[RepLiQA]], [[Lost in the Middle Problem]].

## Liên quan
- [[Amortized Compression]]
- [[Context Bottleneck]]
- [[Hallucination (LLM)]]
- [[Information Loss (Compilation)]]
- [[LLM Serving]]
- [[Nén mô hình ngôn ngữ lớn]]