---
source_count: 1
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
status: review
tags:
- type/note
type: note
updated: '2026-07-12'
---

# FLARE (Forward-Looking Active Retrieval)

**FLARE** sử dụng cơ chế **lặp có điều kiện**: [[Large Language Model|LLM]] sinh ra câu tiếp theo, nếu có token có xác suất thấp → trigger retrieval → regenerate câu đó.

Thuộc **Looping Pattern** trong [[Modular RAG]]. Liên quan: [[Self-RAG]], [[Corrective RAG]].

## Nguồn
- arXiv 2407.21059 ([[Modular RAG]] survey)

## Liên quan
- [[Retrieval Augmented Generation]]

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>
