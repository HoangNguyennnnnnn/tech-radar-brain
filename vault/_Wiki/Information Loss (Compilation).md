---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
summary: Sự mất mát thông tin quan trọng khi biên dịch tài liệu thô thành wiki, gây
  giảm chất lượng phản hồi và tạo ra Compilation Gap trong hệ thống LLM Wiki.
tags:
- type/concept
type: concept
updated: '2026-07-23'
aliases: []
---

# Information Loss (Compilation)

Information Loss (Compilation) là sự mất mát các sự kiện, chi tiết hoặc thông tin quan trọng trong quá trình biên dịch (compilation) [[Raw sources|tài liệu thô]] thành một định dạng cô đọng hơn, chẳng hạn như một wiki cấu trúc hoặc một [[Knowledge base]].

**Nguyên nhân và Bối cảnh:**
Đây là một vấn đề nghiêm trọng trong việc triển khai [[LLM Wiki Pattern by Andrej Karpathy]], đặc biệt khi sử dụng "biên dịch mù quáng" (blind compilation). Các trình biên dịch [[Large Language Model]] có xu hướng nén thông tin quá mức (over-compress), thường là 2-3 lần so với mục tiêu, dẫn đến việc loại bỏ các sự kiện quan trọng mà không có cơ chế kiểm soát.

**Hậu quả:**
*   **Giảm chất lượng phản hồi thảm khốc:** Chất lượng câu trả lời của LLM có thể giảm đáng kể (ví dụ: từ 3.47 xuống 2.14–2.32 trên thang điểm 1-5).
*   **Tỷ lệ lỗi thảm khốc cao:** Dẫn đến tỷ lệ thất bại từ 53% đến 60%.
*   **Tạo ra [[Compilation Gap]]**: Đây là một trong những nguyên nhân chính tạo ra khoảng cách giữa hiệu suất mong đợi và hiệu suất thực tế của các hệ thống LLM Wiki.

**Giải pháp:**
[[WiCER]] được thiết kế để giải quyết vấn đề Information Loss (Compilation). Thuật toán này đánh giá wiki đã biên dịch, chẩn đoán các sự kiện bị mất và sử dụng cơ chế "[[Fact Pinning]]" để buộc chúng phải được bảo toàn trong các lần biên dịch tiếp theo, từ đó tinh chỉnh và cải thiện chất lượng của wiki.

**Liên quan:** [[Compilation Gap]], [[WiCER]], [[LLM Wiki Pattern by Andrej Karpathy]], [[Full-context KV cache inference]], [[Fact Pinning]], [[Large Language Model]], [[Knowledge base]].

## Liên quan
- [[Wiki Compiler App (zhangpelf)]]
- [[Wiki Compiler]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Attention Dilution]]