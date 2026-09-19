---
source_count: 10
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Hệ thống benchmark đầu tiên đánh giá các điều kiện cụ thể mà GraphRAG vượt trội hơn so với RAG truyền thống."
aliases: []
---

# GraphRAG-Bench

**GraphRAG-Bench** là hệ thống benchmark đầu tiên được thiết kế để đánh giá toàn diện và xác định các điều kiện cụ thể khi nào [[GraphRAG]] thực sự vượt trội hơn so với vanilla RAG ([[RAG truyền thống]]).

Hệ thống benchmark này được đề xuất trong nghiên cứu năm 2026: *"When to use Graphs in RAG"* (arXiv 2506.05690, tác giả Zhishang Xiang et al.).

## Kết quả đánh giá thực tế
Kết quả thử nghiệm từ benchmark chỉ ra các đặc điểm hiệu năng quan trọng:
- **Fact Retrieval đơn giản:** [[GraphRAG]] thường có hiệu năng kém hơn (underperform) so với [[RAG truyền thống]] khi xử lý các truy vấn tìm kiếm sự thật đơn giản, trực tiếp.
- **Complex Reasoning & Summarization:** [[GraphRAG]] chỉ thể hiện ưu thế vượt trội rõ rệt ở các tác vụ suy luận phức tạp (complex reasoning) và tóm tắt ngữ cảnh (contextual summarization) — những tác vụ đòi hỏi khả năng hiểu và liên kết cấu trúc phân cấp của thông tin.

## Nguồn tài liệu
- Paper gốc (arXiv 2506.05690): <https://alphaxiv.org/abs/2506.05690>

## Liên quan
- [[Retrieval Augmented Generation]]
- [[Graph database]]
- [[Knowledge base]]
- [[Full-Context KV cache inference vs RAG Benchmarks]]
- [[Full-Context KV cache inference vs RAG Benchmarks]]
- [[MuSiQue (Benchmark)]]
- [[Agentic RAG]]
- [[GFM-RAG]]
- [[Corrective RAG]]
- [[Microsoft GraphRAG]]