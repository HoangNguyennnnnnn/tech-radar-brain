---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
summary: Bộ benchmark QA đa miền, không bị nhiễm bẩn, sử dụng tài liệu tổng hợp để
  đánh giá chính xác khả năng truy xuất của LLM.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# RepLiQA

RepLiQA là một bộ benchmark QA (Question Answering) được giới thiệu bởi Montero et al. [2024] tại NeurIPS 2024. Nó được thiết kế đặc biệt để không bị nhiễm bẩn (contamination-free), với tất cả tài liệu được tạo tổng hợp (synthetically generated) và được xác minh là không có trong các tập dữ liệu huấn luyện [[Large Language Model]].

**Đặc điểm chính:**
*   **Đa miền:** Bao gồm 17 lĩnh vực chủ đề (topic domains) khác nhau.
*   **Quy mô lớn:** Mỗi chủ đề có 80 tài liệu và 400 cặp QA, tổng cộng 1.360 tài liệu và 6.800 câu hỏi.
*   **Kích thước ngữ cảnh:** Các tập tài liệu theo chủ đề dao động từ 55K đến 95K token (chiếm 57% đến 99% cửa sổ ngữ cảnh 96K token).
*   **Độ chính xác truy xuất:** Mỗi câu hỏi chỉ có thể được trả lời từ tài liệu nguồn của nó, cho phép đo lường độ chính xác truy xuất một cách chính xác.
*   **[[Raw sources|Tài liệu thô]]:** Các tài liệu trong RepLiQA là tài liệu thô, chưa được biên tập hay biên dịch trước, làm cho nó trở thành một môi trường thử nghiệm lý tưởng cho các vấn đề như [[Compilation Gap]].

**Vai trò trong nghiên cứu WiCER:**
RepLiQA được sử dụng làm môi trường thử nghiệm chính để đánh giá [[Compilation Gap]] và hiệu quả của thuật toán [[WiCER]]. Nó giúp định lượng khi nào [[Full-context KV cache inference]] bắt đầu suy giảm chất lượng do [[Attention Dilution]] và khi nào biên dịch mù quáng dẫn đến [[Information Loss (Compilation)]] thảm khốc.

**Liên quan:** [[WiCER]], [[Compilation Gap]], [[Full-context KV cache inference]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Policygenius (Corpus)]], [[Large Language Model]].

## Liên quan
- [[RULER (Benchmark)]]
- [[NeuCLIR Dataset]]
- [[RepLiQA Benchmark và Cấu hình Thực nghiệm Hệ thống]]
- [[ResearchyQuestions Dataset]]
- [[Multi-hop Question Answering (QA)]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[MuSiQue (Benchmark)]]
- [[Retrieval Augmented Generation]]
- [[Structured Knowledge Compilation]]