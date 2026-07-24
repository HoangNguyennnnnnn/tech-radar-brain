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

**[[Knowledge base]]** (Cơ sở tri thức) dùng mô hình dữ liệu **đồ thị** để biểu diễn và thao tác trên tri thức liên kết. 

## Cấu trúc và Thành phần
*   **Thành phần**: Gồm các Thực thể (Nodes/Entities - ví dụ: đối tượng, sự kiện, khái niệm) và Mối quan hệ (Edges/Relations) giữa chúng. Mỗi mối quan hệ thường có một loại cụ thể (ví dụ: "là tác giả của", "làm việc tại").
*   **Định dạng**: Biểu diễn dưới dạng các bộ ba (subject, predicate, object) triples.
*   **Phân biệt**: Khác với [[Ontology (information science)|ontology]] (chứa schema/lược đồ), Knowledge Graph chứa các instances (thực thể cụ thể).
*   **Ví dụ thực tế**: Google Knowledge Graph (2012), Wikidata, DBpedia, YAGO.

## Công nghệ & Cơ chế truy vấn
Vì các thực thể đã được nối sẵn và quan hệ được lưu trực tiếp, các truy vấn "đi theo cạnh" diễn ra rất nhanh.
*   **Cơ sở dữ liệu Đồ thị**: Nền tảng lưu trữ hiệu quả là các [[Graph_database|graph database]] như [[Neo4j]] hoặc [[FalkorDB]].
*   **Thư viện hỗ trợ**: [[NetworkX]] (thư viện Python phổ biến để làm việc với đồ thị).
*   **Giải pháp thay thế siêu nhẹ (Triết lý của dự án)**: 
    *   Hệ thống đã **gỡ bỏ** tầng Graph DB cồng kềnh ([[Neo4j]]), chuyển sang quản lý tri thức cá nhân [[Personal Knowledge Management]] kiểu wiki markdown liên kết bằng wikilink. Bản thân cấu trúc này là một dạng knowledge graph nhẹ (note = node, wikilink = edge) và có thể trực quan hóa bằng Graph View của [[Obsidian (software)|Obsidian]] mà không cần cài đặt phức tạp.
    *   Ở dưới nền (VaultFS Local), hệ thống sử dụng SQLite để cache vector và index đồ thị siêu nhẹ. Sự kết hợp giữa [[Obsidian (software)|Obsidian]] + SQLite là combo chuẩn cho $0 hạ tầng.

## Ứng dụng trong AI và Tìm kiếm
Đồ thị tri thức giúp các hệ thống AI có khả năng suy luận, giải thích và cung cấp ngữ cảnh phong phú:
*   **[[Semantic Search]]**: Cải thiện khả năng tìm kiếm bằng cách hiểu ngữ nghĩa và mối quan hệ giữa các khái niệm thay vì chỉ khớp từ khóa bề mặt.
*   **[[Knowledge Integration (AI)]]**: Tích hợp thông tin từ nhiều nguồn khác nhau để tạo ra góc nhìn toàn diện, có cấu trúc.
*   **Hỗ trợ RAG nâng cao ([[GraphRAG]])**: 
    *   Phù hợp cho các câu hỏi **đa-hợp** (multi-hop) hơn là tìm kiếm văn bản truyền thống.
    *   Sử dụng [[Large Language Model]] (LLM) để thực hiện [[Entity-Relation Extraction]] (trích xuất thực thể và quan hệ từ văn bản) để dựng đồ thị.
    *   Hỗ trợ [[Hybrid Retrieval (GraphRAG)]] và [[Community Detection (GraphRAG)]] nhằm giải quyết các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] và [[Global Queries]].
*   **Các ứng dụng khác**: Hệ thống khuyến nghị (recommendation), phát hiện thuốc (drug discovery), và hệ thống hỏi đáp (QA).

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