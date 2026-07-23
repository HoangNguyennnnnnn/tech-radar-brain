---
source_count: 1
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
---

# Corrective RAG (CRAG)

**Corrective RAG** thêm một lớp **đánh giá chất lượng** sau khi retrieve:
- Relevance score **cao** → dùng trực tiếp.
- Relevance score **thấp** → tinh chỉnh query và tìm kiếm thêm từ web.
- **Mơ hồ** → kết hợp cả hai nguồn.

Đặc biệt hữu ích khi [[Knowledge base|knowledge base]] nội bộ không đủ phủ.

Liên quan: [[Self-RAG]], [[FLARE]], [[Agentic RAG]].

## Nguồn
- arXiv 2501.09136

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136>

## Liên quan
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[Modular RAG]]