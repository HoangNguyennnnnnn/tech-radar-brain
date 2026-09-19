---
aliases:
- GraphRAG của Microsoft
source_count: 2
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG|2026-05-29 Tim hieu ve GraphRAG]]'
status: draft
summary: Framework của Microsoft kết hợp Đồ thị tri thức với Retrieval Augmented Generation
  để cải thiện khả năng truy xuất và tổng hợp thông tin.
tags:
- type/concept
type: concept
updated: '2026-07-26'
---

# Microsoft GraphRAG

Microsoft GraphRAG là một framework cụ thể được phát triển bởi Microsoft để triển khai kiến trúc [[GraphRAG]]. Nó cung cấp các công cụ và quy trình để kết hợp [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs) với [[Retrieval Augmented Generation]] nhằm cải thiện khả năng truy xuất và tổng hợp thông tin của [[Large Language Model]] (LLM).

Framework này được khuyến nghị sử dụng trong các ứng dụng [[GraphRAG]] để xây dựng các hệ thống có khả năng xử lý các [[Global Queries]] và [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] một cách hiệu quả.

## Liên quan
- [[NexusFramework]]
- [[Graph database]]
- [[Named entity recognition]]
- [[MuSiQue (Benchmark)]]
- [[LlamaIndex]]
- [[Query Rewriting (RAG)]]
- [[Multimodal RAG]]
- [[GraphRAG-Bench]]
- [[Retrieval-Augmented Generation]]
- [[GFM-RAG]]
- [[Knowledge base]]
- [[Corrective RAG]]
- [[Modular RAG]]
- [[Agentic RAG]]
- [[NetworkX]]
- [[FalkorDB]]
- [[Query Decomposition (RAG)]]
- [[Knowledge Integration (AI)]]
- [[Knowledge Graph]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[Community Detection (GraphRAG)]]
- [[Entity-Relation Extraction]]

Thư viện Python chính thức do Microsoft phát triển nhằm hiện thực hóa phương pháp [[GraphRAG]] thông qua hai pha Indexing và Querying.

## Giới thiệu
Microsoft GraphRAG là một thư viện thực tế chính thức được viết bằng Python, triển khai kiến trúc [[GraphRAG]]. Hệ thống này được chia thành hai pha chính: **Pha Indexing** (Lập chỉ mục) và **Pha Querying** (Truy vấn).

### 1. Pha Indexing (Lập chỉ mục)
Pha Indexing là một trong các pha chính trong GraphRAG của Microsoft. Quá trình lập chỉ mục trải qua các bước cụ thể:
- **Chia nhỏ văn bản (Text Chunking):** Pha Indexing của [[GraphRAG]] (Microsoft) bao gồm việc chia nhỏ văn bản thành các phân đoạn xử lý phù hợp.
- **Trích xuất tri thức:** Pha Indexing của GraphRAG (Microsoft) sử dụng LLM để trích xuất Thực thể và Quan hệ từ dữ liệu thô.
- **Phân cụm đồ thị:** Pha Indexing của GraphRAG (Microsoft) chạy [[Leiden algorithm|thuật toán phát hiện cộng đồng (Leiden algorithm)]] để phân cụm đồ thị.
- **Tóm tắt cộng đồng (Community Summarization):** Pha Indexing của GraphRAG (Microsoft) sử dụng LLM để tóm tắt từng cụm cộng đồng, tạo tiền đề cho các truy vấn cấp cao.

### 2. Pha Querying (Truy vấn)
Pha Querying là một trong các pha chính trong GraphRAG của Microsoft, cung cấp hai chế độ tìm kiếm riêng biệt:
- **Local Search:** Local Search trong pha Querying của GraphRAG (Microsoft) tập trung vào thực thể và các mối quan hệ lân cận trực tiếp. Do đó, Local Search thích hợp cho các câu hỏi chi tiết về một thực thể.
- **Global Search:** Global Search trong pha Querying của GraphRAG (Microsoft) dựa trên các bản tóm tắt cộng đồng để tổng hợp câu trả lời. Nhờ đó, Global Search được dùng để trả lời các [[Global Queries|truy vấn tổng quát]] toàn hệ thống.

Microsoft GraphRAG là một Framework được đề xuất nhằm hỗ trợ việc triển khai [[GraphRAG]]. Framework này cung cấp các công cụ và cấu trúc để tích hợp [[Đồ thị tri thức]] với quy trình [[Retrieval-Augmented Generation]] truyền thống, giúp nâng cao khả năng truy xuất và tổng hợp thông tin cho các tác vụ phức tạp.