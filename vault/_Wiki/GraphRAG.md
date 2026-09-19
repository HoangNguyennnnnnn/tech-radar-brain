---
aliases: ["GraphRAG", "Graph RAG", "RAG đồ thị", "Đồ thị RAG"]
source_count: 11
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG.md
- 00_Inbox\2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-05-29_Tim_hieu_ve_GraphRAG|2026-05-29 Tim hieu ve GraphRAG]]'
status: draft
summary: Phương pháp kết hợp Knowledge Graph và RAG truyền thống để nâng cao khả năng
  xử lý truy vấn phức tạp và Global Queries.
tags:
- type/concept
type: concept
updated: '2026-09-18'
---

# GraphRAG

Phương pháp kết hợp giữa [[Knowledge Graph|Đồ thị tri thức]] và [[RAG truyền thống]] để nâng cao khả năng xử lý truy vấn phức tạp và [[Global Queries]].

## Nguyên lý hoạt động và Cấu trúc

GraphRAG là sự kết hợp chặt chẽ giữa [[Knowledge Graph]] ([[Knowledge Graph|Đồ thị tri thức]]) và [[Retrieval-Augmented Generation]], giải quyết triệt để các hạn chế của [[RAG truyền thống]]. Trong khi phương pháp [[RAG truyền thống]] chỉ đơn thuần chia nhỏ văn bản phẳng thành các chunk, lưu vector và thực hiện so khớp độ tương đồng theo [[Cosine similarity]], cách tiếp cận này thường gặp khó khăn lớn đối với các câu hỏi mang tính tổng quát hoặc câu hỏi cần liên kết nhiều thực thể cách xa nhau, hay còn gọi là [[Multi-hop Question Answering (QA)]].

Để khắc phục, GraphRAG vận dụng [[Large Language Model]] để đọc qua tài liệu, thực hiện [[Entity-Relation Extraction]] nhằm trích xuất cấu trúc thông tin dưới dạng các Thực thể (Nodes) và Mối quan hệ (Edges). Các thành phần này sau đó được kết nối lại thành một mạng lưới tri thức toàn diện. 

| Phương pháp | Cơ chế lưu trữ cốt lõi | Khả năng xử lý [[Thuật toán — Multi-hop & Bandit|Multi-hop]] & Global |
| :--- | :--- | :--- |
| [[RAG truyền thống]] | Văn bản phẳng, [[Vector Database]] | Thấp (Dễ gặp hiện tượng [[Lost in the Middle Problem]]) |
| GraphRAG | [[Knowledge Graph|Đồ thị tri thức]] ([[NetworkX]], [[Neo4j]]) | Cao (Tối ưu cho cả truy vấn cục bộ và vĩ mô) |

## Lưu trữ và Kỹ thuật Truy vấn

Hệ thống đồ thị tri thức trong các giải pháp GraphRAG thường được lưu trữ cấu trúc đồ thị thông qua các thư viện xử lý đồ thị như [[NetworkX]] hoặc các cơ sở dữ liệu chuyên dụng như [[Neo4j]] và [[FalkorDB]]. 

Để trả lời các [[Global Queries]] (truy vấn vĩ mô) và truy vấn sâu, hệ thống áp dụng các cơ chế phân tích nâng cao:
- **Phân cụm và Tóm tắt**: Gom cụm các thực thể liên quan (ví dụ sử dụng [[Leiden algorithm]] hoặc [[Louvain Community Detection]]) và viết báo cáo tóm tắt giúp trả lời các câu hỏi toàn cảnh.
- **Truy vấn Kết hợp**: Kết hợp linh hoạt giữa tìm kiếm vector ngữ nghĩa truyền thống và duyệt đồ thị thông qua [[Hybrid Retrieval (GraphRAG)]] hoặc các thuật toán xếp hạng như Topological graph boost (PPR).

## Hệ sinh thái và Framework hỗ trợ

Việc triển khai GraphRAG đòi hỏi sự tích hợp của các framework và công cụ lưu trữ hiện đại. Các framework tiêu biểu được khuyên dùng bao gồm [[Microsoft GraphRAG]], [[LlamaIndex]], và [[LangChain]]. Về mặt hạ tầng lưu trữ đồ thị, hai lựa chọn hàng đầu là [[Neo4j]] và [[FalkorDB]]. Các phương pháp này giúp tối ưu hóa hiệu suất truy xuất dữ liệu phức tạp và tổng hợp thông tin ở mức độ vĩ mô trong các hệ thống [[Advanced RAG]] và [[Modular RAG]].

## Liên quan
- [[WikiEval (Dataset)]]
- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[Hippocampus (HippoRAG)]]
- [[Naive RAG]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[RAG-RL]]