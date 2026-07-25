---
source_count: 1
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# QMD (Local Search Engine)

Type: tool
Aliases: [[[qmd]] search engine, Tobi Lutke [[qmd]]]
Summary: Công cụ tìm kiếm cục bộ dành cho file markdown do Tobi Lutke phát triển, tích hợp tìm kiếm kết hợp [[Thuật toán — BM25|BM25]]/vector với cơ chế re-ranking bằng LLM.

**QMD** là cỗ máy tìm kiếm cục bộ được khuyến nghị tích hợp vào hệ thống [[LLM Wiki Pattern by Andrej Karpathy]] để xử lý các kho wiki dung lượng lớn. Hoạt động dưới dạng công cụ dòng lệnh (CLI) lẫn máy chủ MCP (Model Context Protocol), QMD giúp [[Claude Code]] hoặc các agent khác truy vấn nhanh chóng và chính xác các tài liệu markdown thay vì phải duyệt thủ công toàn bộ Index (wiki/index.md).

## Liên quan
- [[qmd]]
- [[Semantic Search]]
- [[Multi-modal Search]]
- [[atomicstrata-llm-wiki-compiler]]