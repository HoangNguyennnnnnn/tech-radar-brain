---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
summary: Thách thức nén thông tin quá mức khi biên dịch tài liệu thô thành LLM Wiki,
  gây mất mát dữ liệu và giảm chất lượng phản hồi.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# Compilation Gap

Compilation Gap là một thuật ngữ mô tả thách thức trong việc biên dịch (compile) các [[Raw sources|tài liệu thô]] (raw documents) thành một wiki hoặc [[Knowledge base]] có cấu trúc cho các hệ thống [[LLM Wiki Pattern by Andrej Karpathy]] mà không làm mất đi các sự kiện quan trọng (critical facts) một cách thảm khốc.

**Vấn đề:**
Khi thực hiện biên dịch mù quáng (blind compilation), các trình biên dịch [[Large Language Model]] có xu hướng nén thông tin quá mức (over-compress), thường là 2-3 lần so với mục tiêu, dẫn đến [[Information Loss (Compilation)]] đáng kể. Sự mất mát này làm giảm chất lượng phản hồi của LLM một cách nghiêm trọng.

**Hậu quả:**
*   Chất lượng câu trả lời giảm mạnh: Ví dụ, điểm chất lượng trung bình giảm từ 3.47 (ngữ cảnh đầy đủ thô) xuống 2.14–2.32 trên thang điểm 1-5.
*   Tỷ lệ lỗi thảm khốc cao: Dẫn đến tỷ lệ thất bại từ 53% đến 60%.

**Giải pháp:**
[[WiCER]] được đề xuất như một thuật toán lặp lại để đóng Compilation Gap. [[WiCER]] đánh giá các wiki đã biên dịch, chẩn đoán các sự kiện bị bỏ qua và buộc chúng phải được bảo toàn trong các lần biên dịch tiếp theo thông qua [[Fact Pinning]].

**Bối cảnh:**
Vấn đề này trở nên rõ rệt khi cố gắng triển khai [[Full-context KV cache inference]] ở quy mô lớn, nơi việc tải toàn bộ tài liệu thô vào ngữ cảnh có thể dẫn đến [[Attention Dilution]], và việc biên dịch chúng mà không có cơ chế tinh chỉnh sẽ gây ra mất mát thông tin không thể chấp nhận được.

**Liên quan:** [[WiCER]], [[LLM Wiki Pattern by Andrej Karpathy]], [[Full-context KV cache inference]], [[Information Loss (Compilation)]], [[Attention Dilution]], [[Fact Pinning]], [[Knowledge base]], [[Large Language Model]].

## Liên quan
- [[Wiki Compression and Hardware Benchmark]]
- [[Open Knowledge Format (OKF)]]
- [[LLM Wiki App (nashsu)]]
- [[Generalization Gap]]
- [[Structured Knowledge Compilation]]
- [[Lost in the Middle Problem]]
- [[Wiki Compiler App (zhangpelf)]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Wiki Compiler]]