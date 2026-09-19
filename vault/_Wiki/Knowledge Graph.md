---
aliases:
- KG
- Knowledge Graph
- Đồ thị tri thức
source_count: 6
sources:
- '[[Knowledge_graph|Wikipedia: Knowledge graph]]'
- '[[Graph_database|Wikipedia: Graph database]]'
- '[[Neo4j|Wikipedia: Neo4j]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- 00_Inbox\Knowledge_graph.md
- '[[Knowledge_graph|Knowledge graph]]'
status: review
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Cơ sở tri thức sử dụng mô hình dữ liệu đồ thị để lưu trữ và biểu diễn các thực thể liên kết cùng ngữ nghĩa của chúng."
---

# Knowledge Graph

Đồ thị tri thức là [[Knowledge base|cơ sở tri thức]] sử dụng mô hình dữ liệu cấu trúc đồ thị để lưu trữ và biểu diễn các thực thể liên kết cùng ngữ nghĩa của chúng.

## Định nghĩa và Cấu trúc

Knowledge Graph (hoặc *Đồ thị tri thức*, tiếng Anh: *Knowledge graph*) là một [[Knowledge base|cơ sở tri thức]] sử dụng mô hình dữ liệu hoặc cấu trúc hình học đồ thị để biểu diễn và thao tác trên dữ liệu. Khác với các [[Traditional Database]] truyền thống, các Knowledge Graph thường được sử dụng để lưu trữ các mô tả có liên kết đan xen giữa nhiều loại thực thể khác nhau như đối tượng, sự kiện, tình huống hoặc các khái niệm trừu tượng.

Trong hệ thống [[Graph database]] và các phương pháp như [[GraphRAG]] hay [[Microsoft GraphRAG]], cấu trúc đồ thị cho phép hệ thống mã hóa các ngữ nghĩa dạng tự do (free-form semantics) hoặc các mối quan hệ ẩn bên dưới các thực thể, hỗ trợ đắc lực cho [[Entity-Relation Extraction]] và [[Community Detection (GraphRAG)]].

## Ứng dụng trong Tri thức và [[LLM Wiki]]

Việc biểu diễn tri thức dưới dạng Knowledge Graph giúp tối ưu hóa khả năng truy vấn cấu trúc, cải thiện [[Hybrid Retrieval (GraphRAG)]] và kết hợp chặt chẽ với các [[Vector Database]] trong hệ sinh thái [[LLM Wiki Compiler]] hoặc [[4-Signal Relevance Model]].

## Liên quan
- [[Personal Knowledge Management]]
- [[LLM Wiki Graph & Search Signals]]
- [[Synthetic Data & Fine-tuning (Knowledge Bases)]]
- [[FalkorDB]]