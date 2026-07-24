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

# Bản đồ — Các biến thể RAG SOTA

> **MOC**: điều hướng toàn bộ các biến thể RAG từ cơ bản đến tiên tiến nhất.

## Ba thế hệ RAG
- [[Retrieval Augmented Generation]] — Naive RAG: Index → Retrieve → Generate (tuyến tính).
- **Advanced RAG** — + Pre/Post processing (query rewriting, re-ranking, HyDE).
- [[Modular RAG]] — LEGO-like modules, 6 flow patterns (Linear, Conditional, Branching, Looping, Tuning).

## Biến thể chuyên biệt
- [[Self-RAG]] — [[Large Language Model|LLM]] tự quyết định khi nào retrieve bằng reflection tokens.
- [[FLARE]] — Lặp có điều kiện: token xác suất thấp → trigger retrieval.
- [[Corrective RAG]] — Tự sửa lỗi retrieval: score thấp → tìm web bổ sung.
- [[GraphRAG]] — [[Knowledge Graph]] + RAG cho câu hỏi multi-hop.
- [[Agentic RAG]] — Autonomous agents, paradigm SOTA nhất (4 design patterns).

## Hướng nghiên cứu mới (2026)
- **RAG-RL** (arXiv 2503.12759) — Curriculum learning train cả retriever lẫn generator.
- **Stable-RAG** (arXiv 2601.02993) — Giải quyết hallucination do thứ tự documents.
- **[[RAG-MCP]]** (arXiv 2505.03275) — Giải quyết [[Prompt Bloat]] khi chọn từ hàng ngàn MCP tools.
- **MASS-RAG** (arXiv 2604.18509) — Multi-agent synthesis xử lý context nhiễu.
- **HM-RAG** (arXiv 2504.12330) — Hierarchical Multi-Agent [[Multimodal AI|Multimodal]] RAG.
- **A-RAG** (arXiv 2602.03442) — Hierarchical retrieval interfaces với [[Frontier LLMs]].
- **MRAG** (arXiv 2504.08748) — [[Multimodal AI|Multimodal]] RAG (text+image+video).
- **GFM-RAG** (arXiv 2502.01113) — Graph Foundation Model generalize qua nhiều domain.

## Đối lập trong dự án
> RAG tra-cứu-lại **mỗi query**; pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** (dự án dùng) biên dịch kiến thức **một lần** rồi giữ cập nhật. Xem [[Bản đồ — Quản lý tri thức]].

## Liên quan
- [[Agentic RAG Taxonomy]]
- [[Reflection Tokens (Self-RAG)]]
- [[Modular RAG Flow Patterns]]
- [[HyDE (RAG)]]
- [[Tổng quan các biến thể RAG SOTA]]
- [[Query Decomposition (RAG)]]
- [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]