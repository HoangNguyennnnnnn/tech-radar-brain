---
aliases:
- Mem0
source_count: 1
sources:
- '[[2026-06-21_250419413_Mem0_Building_Production-Ready|Mem0 (arXiv 2504.19413)]]'
status: review
summary: 'Kiến trúc bộ nhớ dài hạn cho AI agent: trích xuất → hợp nhất → truy hồi
  thông tin nổi bật qua nhiều phiên (arXiv 2504.19413).'
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Mem0

**Mem0** (arXiv 2504.19413) là kiến trúc **bộ nhớ dài hạn** cho [[AI Agent]], tập trung
**trích xuất → hợp nhất → truy hồi** thông tin nổi bật qua nhiều phiên hội thoại.

## Cơ chế
- Hai pha **extract → update**: [[Large Language Model|LLM]] rút fact quan trọng rồi quyết định **ADD / UPDATE /
  DELETE / NOOP** để giữ bộ nhớ nhất quán.
- Biến thể **graph memory**: node thực thể + cạnh quan hệ cho cấu trúc phức tạp.

## Kết quả (LOCOMO)
- +26% (LLM-as-Judge) so với OpenAI memory; graph variant +~2%.
- **p95 latency thấp hơn 91%**, **tiết kiệm >90% token** so với nhồi full-context.
- Mạnh ở câu hỏi single-hop, temporal, multi-hop, open-domain.

## Liên hệ Second Brain
Bộ quyết định **ADD/UPDATE/NOOP** của ta (`resolve_action`) lấy cảm hứng trực tiếp từ Mem0.
Khác [[A-MEM (Agentic Memory)]] (mạng Zettelkasten + tiến hoá liên kết), Mem0 nhấn
**hợp nhất fact + hiệu năng/chi phí**.

## Liên quan
- [[Agentic RAG]]
- [[Long-Term Memory (AI)]]
- [[Pattern Completion (Memory)]]
- [[Pattern Separation (Memory)]]
- [[Hippocampus (HippoRAG)]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampal Memory Indexing Theory]]