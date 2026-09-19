---
aliases: ["QMD (Local Search Engine)", "qmd search engine", "Tobi Lutke qmd"]
source_count: 3
sources:
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
summary: Công cụ tìm kiếm cục bộ cho tệp markdown, kết hợp BM25, tìm kiếm vector và
  LLM re-ranking để tối ưu hóa truy xuất thông tin.
tags:
- type/concept
type: concept
updated: '2026-09-18'
---

# qmd

Công cụ tìm kiếm cục bộ cho tệp markdown với [[Thuật toán — BM25|BM25]], tìm kiếm vector và LLM re-ranking.

qmd là một công cụ tìm kiếm cục bộ (local search engine) được thiết kế tối ưu cho các tệp markdown (qmd). Khác với các hệ thống tìm kiếm truyền thống, qmd kết hợp đồng thời kỹ thuật tìm kiếm hỗn hợp giữa [[Thuật toán — BM25]] và vector search, kết hợp cùng cơ chế [[Re-ranking (RAG)]] bằng LLM nhằm mang lại độ [[Thuật toán — Reranker (Cross-Encoder)|chính xác cao]] nhất khi [[Information retrieval|truy xuất thông tin]] từ [[Wiki layer (LLM Wiki)]] trong hệ thống [[LLM Wiki Pattern by Andrej Karpathy]].

## Liên quan
- [[Semantic Search]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]

## Cập nhật [2026-09-18]

Công cụ tìm kiếm cục bộ dành cho file markdown do Tobi Lutke phát triển, tích hợp tìm kiếm kết hợp [[Thuật toán — BM25|BM25]]/vector với cơ chế re-ranking bằng LLM.

**QMD** là cỗ máy tìm kiếm cục bộ được khuyến nghị tích hợp vào hệ thống [[LLM Wiki Pattern by Andrej Karpathy]] để xử lý các kho wiki dung lượng lớn. Hoạt động dưới dạng công cụ dòng lệnh (CLI) lẫn máy chủ MCP (Model Context Protocol), QMD giúp [[Claude Code]] hoặc các agent khác truy vấn nhanh chóng và chính xác các tài liệu markdown thay vì phải duyệt thủ công toàn bộ Index (wiki/[[Wiki Index|index.md]]).

## Liên quan
- qmd
- [[Semantic Search]]
- [[Multi-modal Search]]
- [[atomicstrata-llm-wiki-compiler]]