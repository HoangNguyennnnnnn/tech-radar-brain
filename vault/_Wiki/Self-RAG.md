---
source_count: 1
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Self-RAG

**Self-RAG** huấn luyện [[Large Language Model|LLM]] tạo ra các **special reflection tokens** để tự điều khiển quá trình retrieval:
- `[Retrieve]`: Có cần retrieve không?
- `[IsREL]`: Passage retrieved có liên quan không?
- `[IsSUP]`: Câu trả lời có được hỗ trợ bởi passage không?
- `[IsUSE]`: Câu trả lời có hữu ích không?

## Ưu nhược điểm
- **Ưu**: Không retrieve khi không cần → giảm latency và noise.
- **Nhược**: Cần fine-tuning LLM (không plug-and-play).

## Vị trí
Thuộc **Looping Pattern** trong [[Modular RAG]]. Liên quan: [[FLARE]], [[Corrective RAG]].

## Nguồn
- arXiv 2407.21059 ([[Modular RAG]] survey)

## Liên quan
- [[Self-aligned optimization strategy]]
- [[GraphRAG]]
- [[Retrieval Augmented Generation]]
- [[LLM Wiki Pattern by Andrej Karpathy]]

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2407.21059>