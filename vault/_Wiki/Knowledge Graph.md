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

Trong biểu diễn tri thức và suy luận, **Knowledge Graph (Đồ thị tri thức)** là một [[Knowledge base]] (cơ sở tri thức) sử dụng mô hình dữ liệu hoặc cấu trúc topology dạng đồ thị để biểu diễn và thao tác trên dữ liệu. Knowledge graph thường được sử dụng để lưu trữ các mô tả liên kết giữa các thực thể — đối tượng, sự kiện, tình huống hoặc khái niệm trừu tượng — đồng thời mã hóa ngữ nghĩa tự do hoặc các mối quan hệ nằm bên dưới các thực thể đó.

## Cấu trúc và Thành phần
*   **Thành phần**: Gồm các Thực thể (Nodes/Entities — ví dụ: đối tượng, sự kiện, khái niệm) và Mối quan hệ (Edges/Relations) giữa chúng. Mỗi mối quan hệ nối các dữ liệu lại với nhau thành một tập hợp nút và cạnh, cho phép liên kết trực tiếp và truy xuất nhanh chóng chỉ với một thao tác.
*   **Định dạng**: Biểu diễn dưới dạng các bộ ba (`subject`, `predicate`, `object`) triples.
*   **Phân biệt**: Khác với ontology (chứa schema/lược đồ), Knowledge Graph chứa các instances (thực thể cụ thể).
*   **Ví dụ thực tế**: Google Knowledge Graph (2012), Wikidata, DBpedia, YAGO.

## Cơ sở dữ liệu Đồ thị & Công nghệ liên quan
[[Graph database]] (GDB) là cơ sở dữ liệu sử dụng cấu trúc đồ thị cho các truy vấn ngữ nghĩa với các nút (nodes), cạnh (edges) và thuộc tính (properties) để biểu diễn và lưu trữ dữ liệu. Các quan hệ được lưu trữ ưu tiên vĩnh viễn trong cơ sở dữ liệu giúp việc truy vấn quan hệ diễn ra rất nhanh và trực quan cho dữ liệu liên kết mạnh.
*   **Công nghệ & CSDL Đồ thị**: [[Neo4j]] (công ty toàn cầu cung cấp công nghệ quản lý dữ liệu kết nối), FalkorDB.
*   **Thư viện hỗ trợ**: NetworkX (thư viện Python phổ biến để làm việc với đồ thị).
*   **Giải pháp thay thế siêu nhẹ (Triết lý của dự án)**: 
    *   Hệ thống gỡ bỏ tầng Graph DB cồng kềnh, chuyển sang quản lý tri thức cá nhân kiểu wiki markdown liên kết bằng wikilink (note = node, wikilink = edge), trực quan hóa bằng Graph View của Obsidian.
    *   Ở dưới nền (VaultFS Local), sử dụng SQLite để cache vector và index đồ thị siêu nhẹ ($0 hạ tầng).

## Ứng dụng trong AI và Tìm kiếm
Đồ thị tri thức kết hợp với RAG truyền thống tạo thành [[GraphRAG]] nhằm nâng cao khả năng truy xuất dữ liệu phức tạp và tổng hợp thông tin ở mức độ vĩ mô:
*   **So sánh RAG truyền thống vs GraphRAG**: RAG truyền thống chia nhỏ văn bản phẳng, lưu vector và so khớp độ tương đồng, gặp khó khăn với câu hỏi tổng quát hoặc đa bước (Multi-hop). GraphRAG sử dụng LLM trích xuất cấu trúc thông tin thành Nodes và Edges.
*   **Kiến trúc hoạt động của GraphRAG**:
    1. **[[Entity-Relation Extraction]]**: LLM trích xuất Node và Edge từ tài liệu.
    2. **Xây dựng Đồ thị tri thức**: Lưu trữ bằng NetworkX hoặc Neo4j / FalkorDB.
    3. **[[Community Detection (GraphRAG)]]**: Gom cụm thực thể liên quan và viết báo cáo tóm tắt để trả lời câu hỏi vĩ mô (Global Queries).
    4. **Truy vấn Kết hợp (Hybrid Retrieval)**: Kết hợp tìm kiếm vector ngữ nghĩa và duyệt đồ thị.
*   **Framework hỗ trợ**: Microsoft GraphRAG, LlamaIndex, LangChain.
*   **Các ứng dụng khác**: [[Semantic Search]], [[Knowledge Integration (AI)]], hệ thống khuyến nghị, phát hiện thuốc (drug discovery), và [[2WikiMultiHopQA (Benchmark)]].

## Nguồn tham khảo
*   Wikipedia: Knowledge graph
*   [[Graph_database|Wikipedia: Graph database]]
*   [[Neo4j|Wikipedia: Neo4j]]

## Liên quan
*   [[Graph database]]
*   [[Query Expansion (RAG)]]
*   [[Corrective RAG]]
*   [[Modular RAG Flow Patterns]]
*   [[Vector Database]]
*   [[Query Decomposition (RAG)]]
*   [[2WikiMultiHopQA (Benchmark)]]
*   [[Modular RAG]]
*   [[Microsoft GraphRAG]]
*   [[Awesome LLM Knowledge Bases]]