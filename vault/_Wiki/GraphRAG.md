---
aliases:
- GraphRAG
- Graph RAG
- RAG đồ thị
source_count: 10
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
status: draft
summary: RAG truy hồi trên knowledge graph thay vì chunk văn bản rời — đi theo quan
  hệ thực thể.
tags:
- domain/knowledge-graph
- type/concept
type: concept
updated: '2026-07-24'
---

# GraphRAG

**GraphRAG** là một biến thể của [[Retrieval Augmented Generation|RAG]] sử dụng [[Knowledge Graph]] (đồ thị tri thức) để cấu trúc, lưu trữ và truy xuất thông tin thay vì chỉ dựa trên các chunk văn bản rời rạc. Thay vì nhúng tài liệu rồi lấy top-k đoạn gần nghĩa, GraphRAG đi theo **quan hệ thực thể** (entity → relation → entity) để trả lời các câu hỏi cần tổng hợp từ nhiều nguồn (multi-hop).

## Vì sao cần đồ thị (Graph) so với RAG truyền thống

[[Retrieval Augmented Generation|RAG truyền thống]] (vector top-k) thường chia nhỏ văn bản phẳng thành các đoạn nhỏ, chuyển đổi chúng thành [[Vector Database|vector]] và thực hiện so khớp độ tương đồng. Phương pháp này gặp khó khăn đáng kể khi xử lý các [[Global Queries]] (câu hỏi mang tính tổng quát toàn hệ thống) hoặc các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] cần liên kết nhiều thực thể cách xa nhau vì:
- Thông tin cần thiết nằm rải rác ở nhiều tài liệu khác nhau.
- **Nhiễu hoặc thông tin dư thừa chen vào top-k** đẩy các tài liệu chứa tín hiệu thực sự ra ngoài.

[[Knowledge Graph]] nối sẵn các thực thể liên quan nên hệ thống có thể đi thẳng theo các cạnh đồ thị, ít phụ thuộc vào việc đoạn văn có gần nghĩa bề mặt hay không. Cách tiếp cận này giúp mô hình hiểu rõ hơn về mối quan hệ ngữ nghĩa và cấu trúc dữ liệu, cung cấp ngữ cảnh phong phú và có cấu trúc hơn cho [[Large Language Model|LLM]], từ đó giảm thiểu hiện tượng [[Hallucination (LLM)]].

## Kiến trúc hoạt động (4 bước)

1. **Trích xuất thực thể & quan hệ ([[Entity-Relation Extraction]] / [[Named entity recognition|NER]]):** [[Large Language Model|LLM]] đọc tài liệu nguồn, bóc ra các **node** (thực thể) và **edge** (quan hệ/mối liên kết) giữa chúng.
2. **Xây dựng đồ thị:** Lưu trữ cấu trúc đồ thị bằng các thư viện như [[NetworkX]] hoặc các cơ sở dữ liệu đồ thị chuyên dụng như [[Neo4j]] hay [[FalkorDB]].
3. **Phân cụm & tóm tắt ([[Community Detection (GraphRAG)]] / [[Community structure|community detection]], ví dụ [[Leiden algorithm]]):** Gom các thực thể liên quan lại thành các cụm (cộng đồng). Sau đó, các báo cáo tóm tắt (community summaries) được tạo ra từ các cụm này để giúp trả lời các [[Global Queries]] vĩ mô mà tìm kiếm top-k thông thường bỏ sót.
4. **Truy hồi hybrid ([[Hybrid Retrieval (GraphRAG)]]):** Kết hợp tìm kiếm vector ngữ nghĩa ([[Semantic Search]]) với duyệt đồ thị ([[Thuật toán — Multi-hop & Bandit|traversal]]) để truy vấn thông tin, tận dụng cả ngữ cảnh và cấu trúc liên kết.

## Các phương thức truy xuất và tích hợp Knowledge Graph

### 1. Phân loại theo phạm vi truy vấn
- **Local Search:** Tập trung vào các thực thể và mối quan hệ lân cận trực tiếp với truy vấn.
- **Global Search:** Dựa trên các bản tóm tắt cộng đồng (community summaries) để tổng hợp câu trả lời cho các truy vấn tổng quát toàn hệ thống.

### 2. Các cách tích hợp đồ thị tri thức
- **Node Connectivity (Kết nối nút):** Truy xuất các nút (thực thể) và các cạnh (mối quan hệ) trực tiếp liên quan đến truy vấn.
- **Hierarchical Knowledge (Tri thức phân cấp):** Tận dụng cấu trúc phân cấp trong KG để truy xuất thông tin ở các mức độ chi tiết khác nhau, từ khái niệm tổng quát đến chi tiết cụ thể.
- **Multi-hop Reasoning (Suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]]):** Sử dụng các thuật toán duyệt đồ thị (graph traversal) để tìm kiếm các đường đi hoặc chuỗi suy luận giữa các thực thể, giúp trả lời các câu hỏi phức tạp.

## Xếp hạng theo tầm quan trọng

Khi một câu hỏi chạm đến nhiều node, hệ thống cần xác định node nào quan trọng hơn để ưu tiên đưa vào ngữ cảnh. Thuật toán [[PageRank]] giải quyết bài toán này bằng cách "đếm số lượng và chất lượng liên kết tới một node để ước lượng tầm quan trọng". GraphRAG mượn ý tưởng đó dưới dạng [[Thuật toán — Graph Boost (PPR)|personalized PageRank]] (hoặc [[Personalized PageRank (PPR)]] trên subgraph xoay quanh câu hỏi) để tái xếp hạng (rerank) ngữ cảnh trước khi chuyển cho [[Large Language Model|LLM]].

## Quan hệ với dự án này (LLM-Wiki pivot)

Bản thân Second Brain đã **gỡ tầng GraphRAG/[[Neo4j]]** (2026-06-20) vì ở quy mô vừa, một wiki markdown liên kết tay kết hợp với [[Wiki Index]] là đủ hiệu quả và tiết kiệm chi phí hơn nhiều. GraphRAG vẫn là hướng **scale-up** phù hợp khi kho dữ liệu phình to và các câu hỏi multi-hop trở nên quá sâu — lúc đó việc dựng lại graph layer sẽ được cân nhắc.

## Liên quan đến Streaming Knowledge Compilation

Trong nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]], GraphRAG được xếp vào nhóm các phương pháp biên dịch tri thức liên quan.
- **Giả định corpus tĩnh:** Các phương pháp như GraphRAG, [[RAPTOR (RAG)]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống đều giả định một corpus tĩnh. 
- **Sự khác biệt:** [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục (dynamic) trong môi trường streaming và chủ động ghim thông tin quan trọng vào [[KV Cache]]. GraphRAG không trực tiếp giải quyết thách thức của các corpus thông tin động này.

## Công nghệ và thư viện phổ biến
- **Frameworks:** [[Microsoft GraphRAG]] (chính thức từ Microsoft, viết bằng Python), [[LlamaIndex]] (sử dụng PropertyGraphIndex), [[LangChain]].
- **Cơ sở dữ liệu Đồ thị (Graph DB):** [[Neo4j]], [[FalkorDB]].

## Tiến trình tiến hóa công nghệ
[[Retrieval Augmented Generation]] → [[Modular RAG]] → GraphRAG → [[Agentic RAG]] (Graph-Based [[Agentic RAG]]). Xem thêm tại [[Bản đồ — Các biến thể RAG SOTA]].

## Các nghiên cứu và công cụ mở rộng
- [[GraphRAG-Bench]]: Benchmark đánh giá hiệu năng của GraphRAG so với RAG truyền thống.
- [[GFM-RAG]]: Hướng tiếp cận sử dụng Graph Foundation Model để tổng quát hóa khả năng truy xuất đồ thị qua nhiều miền dữ liệu.

## Nguồn tham khảo
- [[Retrieval_augmented_generation|Wikipedia: Retrieval-augmented generation]]
- [[Knowledge_graph|Wikipedia: Knowledge graph]]
- [[PageRank|Wikipedia: PageRank]]
- Bài viết về GraphRAG từ note tiếng Việt giải thích các khái niệm cơ bản: Knowledge Graph construction, [[Community structure|community detection]], và so sánh với RAG truyền thống.

## Liên quan
- [[SGLang]]
- [[Information retrieval]]
- [[Graph database]]
- [[Neocortex (HippoRAG)]]
- [[Reflection Tokens (Self-RAG)]]
- [[RAG-MCP]]
- [[Modular RAG Flow Patterns]]
- [[Small-to-Big Retrieval]]
- [[Chunk Compression (RAG)]]
- [[Query Rewriting (RAG)]]
- [[Query Expansion (RAG)]]
- [[Re-ranking (RAG)]]
- [[HyDE (RAG)]]
- [[Wiki Compiler]]
- [[MuSiQue (Benchmark)]]
- [[FLARE]]
- [[Cache-Augmented Generation (CAG)]]
- [[Self-RAG]]
- [[Corrective RAG]]
- [[Query Decomposition (RAG)]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[Knowledge Integration (AI)]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]
- [[Multi-hop Question Answering (QA)]]
- [[Hippocampus (HippoRAG)]]
- [[Retrieval Encoders]]
- [[Open Information Extraction (OpenIE)]]
- [[Ontology (information science)]]
- [[Enterprise AI]]