---
source_count: 2
sources:
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# qmd

Type: Công cụ tìm kiếm / Tìm kiếm Cục bộ
Summary: Công cụ tìm kiếm cục bộ cho tệp markdown với [[Thuật toán — BM25|BM25]], tìm kiếm vector và LLM re-ranking.
Aliases: qmd search engine, qmd

qmd là một công cụ tìm kiếm cục bộ (local search engine) được thiết kế tối ưu cho các tệp markdown (qmd). Khác với các hệ thống tìm kiếm truyền thống, qmd kết hợp đồng thời kỹ thuật tìm kiếm hỗn hợp giữa [[Thuật toán — BM25]] và vector search, kết hợp cùng cơ chế [[Re-ranking (RAG)]] bằng LLM nhằm mang lại độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] nhất khi truy xuất thông tin từ [[Wiki layer (LLM Wiki)]] trong hệ thống [[LLM Wiki Pattern by Andrej Karpathy]].

## Liên quan
- [[Semantic Search]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]