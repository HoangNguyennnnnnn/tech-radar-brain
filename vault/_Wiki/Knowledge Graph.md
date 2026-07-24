---
aliases:
- KG
- Knowledge Graph
- Đồ thị tri thức
source_count: 5
sources:
- '[[Knowledge_graph|Wikipedia: Knowledge graph]]'
- '[[Graph_database|Wikipedia: Graph database]]'
- '[[Neo4j|Wikipedia: Neo4j]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- 00_Inbox\Knowledge_graph.md
status: review
summary: Knowledge base dùng mô hình đồ thị (node = thực thể, edge = quan hệ) để biểu
  diễn tri thức liên kết.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-24'
---

# Knowledge Graph

**[[Knowledge base]]** dùng mô hình dữ liệu **đồ thị** (node = thực thể: đối tượng/sự kiện/khái
niệm; edge = quan hệ) để biểu diễn và thao tác trên tri thức liên kết. Quan hệ được lưu trực
tiếp nên truy vấn "đi theo cạnh" rất nhanh — nền tảng là một [[Graph_database|graph database]] (vd [[Neo4j]]).

Vì các thực thể đã nối sẵn, knowledge graph hợp với câu hỏi **đa-hop** hơn là khớp văn bản bề
mặt — đó là ý tưởng của [[GraphRAG]]. Đối lập về triết lý: dự án này đã **gỡ** tầng graph DB,
chuyển sang [[Personal Knowledge Management]] kiểu wiki markdown liên kết bằng wikilink —
chính nó cũng là một dạng knowledge graph nhẹ (note = node, wikilink = edge), [[Obsidian (software)|Obsidian]] vẽ được bằng Graph View — không cần cài đặt [[Neo4j]] phức tạp.

## Nguồn
- Wikipedia: Knowledge graph
- [[Graph_database|Wikipedia: Graph database]] · [[Neo4j|Wikipedia: Neo4j]]

## Cập nhật [2026-06-21]

Cập nhật: Mặc dù dự án đã gỡ bỏ [[Neo4j]]/GraphDB cồng kềnh, nhưng ở dưới nền (VaultFS Local), hệ thống vẫn đang sử dụng SQLite để cache vector và index đồ thị siêu nhẹ. Khẳng định: [[Obsidian (software)|Obsidian]] + SQLite là combo chuẩn cho $0 hạ tầng.

## Liên quan
- [[Graph database]]
- [[Query Expansion (RAG)]]
- [[Corrective RAG]]
- [[Modular RAG Flow Patterns]]
- [[Vector Database]]
- [[Query Decomposition (RAG)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[Modular RAG]]
- [[Microsoft GraphRAG]]
- [[Awesome LLM Knowledge Bases]]

## Cập nhật [2026-07-24]

Knowledge Graph (Đồ thị tri thức) là một cấu trúc dữ liệu biểu diễn thông tin dưới dạng mạng lưới các Thực thể (Nodes) (ví dụ: người, địa điểm, khái niệm) và Mối quan hệ (Edges) giữa chúng. Mỗi mối quan hệ thường có một loại cụ thể (ví dụ: "là tác giả của", "làm việc tại").

**Ứng dụng trong AI:**
Knowledge Graph đóng vai trò quan trọng trong nhiều hệ thống [[AI Agent]] và [[Công nghệ Tạo sinh]], đặc biệt là trong [[Retrieval Augmented Generation]] (RAG) nâng cao.
*   **[[GraphRAG]]**: Là một sự kết hợp mạnh mẽ giữa Đồ thị tri thức và RAG truyền thống. Trong [[GraphRAG]], [[Large Language Model]] (LLM) được sử dụng để thực hiện [[Entity-Relation Extraction]], trích xuất các Thực thể (Nodes) và Mối quan hệ (Edges) từ văn bản để xây dựng đồ thị. Sau đó, đồ thị này được sử dụng để hỗ trợ [[Hybrid Retrieval (GraphRAG)]] và [[Community Detection (GraphRAG)]], giúp giải quyết các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] và [[Global Queries]] mà RAG truyền thống gặp khó khăn.
*   **[[Knowledge Integration (AI)]]**: Đồ thị tri thức là nền tảng lý tưởng để tích hợp thông tin từ nhiều nguồn khác nhau, tạo ra một cái nhìn toàn diện và có cấu trúc.
*   **[[Semantic Search]]**: Cải thiện khả năng tìm kiếm bằng cách hiểu ngữ nghĩa và mối quan hệ giữa các khái niệm, không chỉ dựa vào từ khóa.

**Công nghệ liên quan:**
*   **Cơ sở dữ liệu Đồ thị**: Các hệ thống như [[Neo4j]] và [[FalkorDB]] được thiết kế để lưu trữ và truy vấn Knowledge Graph một cách hiệu quả.
*   **Thư viện**: [[NetworkX]] là một thư viện Python phổ biến để làm việc với đồ thị.

Đồ thị tri thức giúp các hệ thống AI có khả năng suy luận, giải thích và cung cấp thông tin chính xác hơn bằng cách cung cấp một cấu trúc ngữ cảnh phong phú.

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Knowledge graph là đồ thị tri thức biểu diễn thực thể (entities) và quan hệ (relations) giữa chúng. Cấu trúc: (subject, predicate, object) triples. Ví dụ: Google Knowledge Graph (2012), Wikidata, DBpedia, YAGO. Phân biệt với [[Ontology (information science)|ontology]]: KG chứa instances, [[Ontology (information science)|ontology]] chứa schema. Ứng dụng: search, QA, recommendation, drug discovery.