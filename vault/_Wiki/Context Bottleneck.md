---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Hạn chế về chi phí tính toán quadratic của Attention và KV Cache lớn, gây khó khăn khi triển khai LLM với ngữ cảnh dài."
aliases: []
---

# Context Bottleneck

Context Bottleneck là một thách thức lớn trong việc triển khai các [[Large Language Model|LLM]] với ngữ cảnh dài một cách hiệu quả và có thể mở rộng.

**Nguyên nhân:**
*   **Chi phí quadratic của Attention**: Cơ chế attention trong [[Transformer (deep learning)]] có chi phí tính toán tăng theo bình phương độ dài ngữ cảnh, khiến việc xử lý các ngữ cảnh rất dài trở nên cực kỳ tốn kém.
*   **Dấu chân [[KV Cache]] lớn**: Kích thước của [[KV Cache]] (Key-Value Cache) tăng tuyến tính với độ dài ngữ cảnh, dẫn đến yêu cầu bộ nhớ lớn và hạn chế khả năng phục vụ đồng thời (concurrent serving) các yêu cầu.

**Hậu quả:**
*   **Chi phí triển khai cao**: Các chi phí tính toán và bộ nhớ tăng vọt khiến việc triển khai [[Large Language Model|LLM]] với ngữ cảnh dài trở nên không khả thi về mặt kinh tế.
*   **Hạn chế khả năng mở rộng**: Khó khăn trong việc mở rộng quy mô hệ thống để xử lý lượng lớn yêu cầu với ngữ cảnh dài.

**Giải pháp của [[Latent Context Compilation]]:**
[[Latent Context Compilation]] đề xuất một giải pháp bằng cách chắt lọc các ngữ cảnh dài thành các [[Buffer Tokens]] nhỏ gọn, không trạng thái và có thể di động. Điều này giúp giảm đáng kể độ dài đầu vào thực tế mà mô hình cần xử lý, từ đó giảm chi phí tính toán và bộ nhớ liên quan đến [[KV Cache]], khắc phục Context Bottleneck.

## Liên quan
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Prompt engineering]]
- [[Tối ưu hóa Kiến trúc Transformer và Mô hình Hỗn hợp Chuyên gia (MoE)]]
- [[Lịch sử và Tiến hóa của Kiến trúc Transformer]]
- [[Transformer (deep learning)]]
- [[KVzip]]
- [[Long-Context Language Model Inference]]
- [[Nén KV Cache]]
- [[Latent Context Language Models (LCLMs)]]
- [[Catastrophic Forgetting]]
- [[Attention Dilution]]
- [[Context Reconstruction Task]]
- [[KV Cache Optimization]]
- [[Self-aligned optimization strategy]]