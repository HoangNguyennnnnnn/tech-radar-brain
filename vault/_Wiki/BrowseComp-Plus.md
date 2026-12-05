---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- BrowseComp+
- BrowseComp-Plus (1K documents)
summary: "BrowseComp-Plus là benchmark multi-hop QA yêu cầu suy luận trên 1000 tài liệu ngoại tuyến được chọn ngẫu nhiên."
---

# BrowseComp-Plus

BrowseComp-Plus là benchmark câu hỏi [[Thuật toán — Multi-hop & Bandit|đa bước]] ([[Multi-hop Question Answering (QA)|multi-hop QA]]) yêu cầu suy luận trên 1000 tài liệu ngoại tuyến được chọn ngẫu nhiên.

Trang mô tả benchmark đa bước BrowseComp-Plus dành cho suy luận trên tập tài liệu ngoại tuyến lớn.

## Tổng quan và Cấu trúc Benchmark

BrowseComp-Plus là một benchmark câu hỏi đa bước (multi-hop QA) được thiết kế đặc biệt để yêu cầu hệ thống thực hiện suy luận trên **1000 tài liệu ngoại tuyến** được chọn ngẫu nhiên. 

Kết quả đánh giá trên BrowseComp+ được báo cáo dựa trên tham số $k = 1000$ tài liệu và áp dụng trên một tập con gồm **20 tác vụ** được chọn từ tổng số **150 tác vụ** gốc.

## Liên quan
- [[2WikiMultiHopQA (Benchmark)]]