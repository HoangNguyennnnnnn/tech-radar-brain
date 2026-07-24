---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# BatchWiCER and Compilation Architecture

- Type: Compilation Algorithm / Batch Processing
- Summary: Thuật toán BatchWiCER biên dịch corpus bài báo thành wiki tối ưu với chi phí và đảm bảo hội tụ.
- Aliases: BatchWiCER, BatchWiCER compilation, batch WiCER convergence guarantee

Thuật toán **[[BatchWiCER and Academic References]]** nhận vào một corpus bài báo $D$ cùng token budget $B$ để sản xuất một wiki đã biên dịch $W$. Chi phí biên dịch của BatchWiCER đạt $O(|D| \cdot |K|)$ LLM calls, chủ yếu bị chi phối bởi bước trích xuất fact trong bước 1. 

batch WiCER convergence guarantee đảm bảo rằng mỗi lần tái biên dịch toàn bộ (full recompilation) hội tụ trong tối đa 2 vòng lặp của chu trình Compile–Evaluate–Refine. Prompt biên dịch wiki yêu cầu phần wiki được tạo phải có độ dài từ 200 đến 300 từ và viết theo phong cách bách khoa toàn thư (encyclopedia style).

## Liên quan
- [[Wiki Compression and Hardware Benchmark]]
- [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]
- [[BatchWiCER and Academic References]]
- [[Online WiCER framework]]