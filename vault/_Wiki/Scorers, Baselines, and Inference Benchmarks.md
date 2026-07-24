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

# Scorers, Baselines, and Inference Benchmarks

- Type: Benchmark / Model Scorer Architecture
- Summary: Thống kê hiệu suất các phân loại viên (classification head), zero-shot scorer, hybrid router và đo lường độ trễ phần cứng.
- Aliases: Classification head, Zero-shot scorer, State-aware regression head, Hybrid router

Các thực nghiệm so sánh phương pháp chấm điểm (**Scorers, Baselines, and Inference Benchmarks**) chỉ ra rằng classification head đạt AUROC 0.728 và F1 0.212, trong khi zero-shot baseline đạt AUROC 0.541 và F1 0.157. Majority-class baseline đạt độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] nhất 0.928 bằng cách dự đoán toàn bộ là negative. 

Khi sử dụng **Hybrid router**, hệ thống chỉ chuyển 4% bài báo mơ hồ sang zero-shot, giúp đạt độ chính xác tương đương nhưng giữ lại 83% throughput của chế độ head-only ở mức 31,607 art/hr. Về hiệu năng phần cứng trên Apple M4, hidden state path đạt độ trễ 94.5 ms (38,102 art/hr), classification head path đạt 94.8 ms (37,992 art/hr), zero-shot path đạt 456.9 ms (7,879 art/hr), và hybrid path đạt 113.9 ms (31,607 art/hr).

## Liên quan
- [[Finance domain instantiation (Online WiCER)]]
- [[Online WiCER framework]]
- [[Experimental Results and Scoring Performance]]