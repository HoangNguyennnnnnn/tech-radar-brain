---
source_count: 1
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Các câu hỏi tổng quát yêu cầu tổng hợp thông tin từ nhiều nguồn hoặc thực thể khác nhau trong tập dữ liệu lớn."
aliases: ["Câu hỏi vĩ mô"]
---

# Global Queries

Global Queries (Câu hỏi vĩ mô) là các loại câu hỏi mang tính tổng quát, bao quát hoặc yêu cầu tổng hợp thông tin từ nhiều nguồn, nhiều thực thể khác nhau trong một tập dữ liệu lớn. Chúng thường đòi hỏi một cái nhìn tổng thể hoặc khả năng liên kết các mảnh thông tin không trực tiếp liền kề.

**Thách thức:**
[[Retrieval Augmented Generation|RAG truyền thống]] thường gặp khó khăn với Global Queries vì chúng chủ yếu dựa vào việc tìm kiếm các đoạn văn bản có độ tương đồng cao. Khi thông tin cần thiết nằm rải rác hoặc cần suy luận qua nhiều bước liên kết, [[RAG truyền thống]] có thể không hiệu quả.

**Giải pháp với [[GraphRAG]]:**
[[GraphRAG]] được thiết kế để giải quyết hiệu quả các Global Queries thông qua kiến trúc của nó, đặc biệt là nhờ vào khả năng [[Community Detection (GraphRAG)]] (gom cụm các thực thể liên quan) và [[Hybrid Retrieval (GraphRAG)]] (kết hợp [[Semantic Search|tìm kiếm ngữ nghĩa]] và duyệt đồ thị). Điều này cho phép hệ thống tổng hợp thông tin từ các phần khác nhau của [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs) để đưa ra câu trả lời toàn diện cho các câu hỏi vĩ mô.

## Liên quan
- [[Multi-modal Search]]
- [[Modular RAG]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Query Decomposition (RAG)]]
- [[Multi-hop Question Answering (QA)]]