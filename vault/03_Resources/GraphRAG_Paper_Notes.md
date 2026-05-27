---
created: 2026-05-23
tags: [type/resource, domain/ai-retrieval, domain/knowledge-graph]
status: review
confidence: medium
related: ["[[GraphRAG]]", "[[Leiden_Algorithm]]", "[[Knowledge_Graph]]"]
last_reviewed: 2026-05-23
---
# GraphRAG — Ghi chú khi đọc

## Nguồn
Microsoft Research, "From Local to Global: A GraphRAG Approach to Query-Focused Summarization".

## Ý chính
- Chèn 3 bước vào RAG truyền thống: graph construction → community detection → community summarization.
- Leiden chạy phân cấp → community tree nhiều mức.
- **Global search** trả lời câu hỏi tổng quát nhờ duyệt community summaries; **local search** cho câu hỏi cụ thể quanh entity.

## Liên hệ dự án
- Đây là blueprint cho Phase 3 → xem [[GraphRAG]], [[Leiden_Algorithm]], [[Knowledge_Graph]].
