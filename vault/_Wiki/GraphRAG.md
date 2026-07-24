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

**GraphRAG** = [[Retrieval_augmented_generation|RAG]] nhưng truy hồi trên một
[[Knowledge_graph|knowledge graph]] thay vì chỉ trên các chunk văn bản rời. Thay vì
nhúng tài liệu rồi lấy top-k đoạn gần nghĩa, GraphRAG đi theo **quan hệ thực thể**
(entity → relation → entity) để trả lời câu hỏi cần tổng hợp nhiều nguồn (multi-hop).

## Vì sao cần graph

[[Retrieval_augmented_generation|RAG]] thuần (vector top-k) yếu ở câu hỏi multi-hop:
thông tin cần nằm rải ở nhiều tài liệu, và **nhiễu/dư thừa chen vào top-k** đẩy tài liệu
tín hiệu ra ngoài. [[Knowledge Graph]] nối sẵn các thực thể liên quan nên đi thẳng theo cạnh,
ít phụ thuộc vào việc đoạn văn có gần nghĩa bề mặt hay không.

## Xếp hạng theo tầm quan trọng

Khi một câu hỏi chạm nhiều node, cần biết node nào quan trọng hơn để ưu tiên.
[[PageRank]] giải đúng bài này: "đếm số lượng và chất lượng link tới một node để ước lượng
tầm quan trọng". GraphRAG mượn ý tưởng đó ([[Thuật toán — Graph Boost (PPR)|personalized PageRank]] trên subgraph quanh câu hỏi)
để rerank ngữ cảnh trước khi đưa cho [[Large Language Model|LLM]].

## Kiến trúc hoạt động (4 bước)

1. **Trích xuất thực thể & quan hệ ([[Named entity recognition|NER]]):** [[Large Language Model|LLM]]
   đọc tài liệu, bóc ra **node** (thực thể) và **edge** (quan hệ) → dựng [[Knowledge Graph|knowledge graph]].
2. **Xây đồ thị:** lưu cấu trúc bằng [[NetworkX]] hoặc graph DB ([[Neo4j]], [[FalkorDB]]).
3. **Phân cụm & tóm tắt ([[Community structure|community detection]], vd [[Leiden algorithm]]):** gom
   thực thể liên quan thành cụm rồi viết báo cáo tóm tắt — trả lời câu hỏi **vĩ mô/global** mà top-k bỏ sót.
4. **Truy hồi hybrid:** trộn [[Semantic Search|tìm vector ngữ nghĩa]] với **duyệt cạnh đồ thị**
   ([[Thuật toán — Multi-hop & Bandit|traversal]]), thay vì chỉ [[Vector Database|vector top-k]] thuần.

> Framework: [[Microsoft GraphRAG]], [[LlamaIndex]], [[LangChain]] · Graph DB: [[Neo4j]], [[FalkorDB]].

## Quan hệ với dự án này (LLM-Wiki pivot)

Bản thân Second Brain đã **gỡ tầng GraphRAG/[[Neo4j]]** (2026-06-20) vì ở quy mô vừa, một
wiki markdown liên kết tay + [[Wiki Index]] là đủ, và rẻ hơn nhiều. GraphRAG vẫn là hướng
**scale-up** khi kho lớn và câu hỏi multi-hop sâu — lúc đó cân nhắc dựng lại graph layer.

## Nguồn

- [[Retrieval_augmented_generation|Wikipedia: Retrieval-augmented generation]]
- [[Knowledge_graph|Wikipedia: Knowledge graph]]
- [[PageRank|Wikipedia: PageRank]]

## Cập nhật [2026-06-21]

**Benchmark mới (2026):** Paper "When to use Graphs in RAG" (arXiv 2506.05690, Zhishang Xiang et al.) đề xuất **GraphRAG-Bench** — benchmark đầu tiên đánh giá toàn diện khi nào GraphRAG thực sự vượt trội vanilla RAG. Kết quả chỉ ra: GraphRAG thường underperform với fact retrieval đơn giản, chỉ mạnh hơn rõ rệt ở complex reasoning và contextual summarization yêu cầu hiểu cấu trúc phân cấp.

**GFM-RAG** (arXiv 2502.01113): Graph Foundation Model chuyên dụng cho graph retrieval, có thể generalize qua nhiều domain khác nhau.

Chuỗi tiến hoá: [[Retrieval Augmented Generation]] → [[Modular RAG]] → GraphRAG → [[Agentic RAG]] (Graph-Based [[Agentic RAG]]). Xem [[Bản đồ — Các biến thể RAG SOTA]].

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2506.05690>
- Paper gốc: <https://alphaxiv.org/abs/2502.01113>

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
- [[Personalized PageRank (PPR)]]

## Cập nhật [2026-07-23]

GraphRAG là một phương pháp [[Retrieval Augmented Generation|RAG]] sử dụng [[Knowledge Graph]] ([[Knowledge Graph|đồ thị tri thức]]) để cấu trúc và truy xuất thông tin. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một trong những phương pháp biên dịch tri thức liên quan.

**Đặc điểm chính:**
*   **Cấu trúc [[Knowledge Graph]]:** Thay vì truy xuất từ các tài liệu thô, GraphRAG xây dựng một [[Knowledge Graph]] từ corpus. [[Knowledge Graph]] tổ chức thông tin dưới dạng các thực thể (entities) và mối quan hệ (relationships) giữa chúng.
*   **Truy xuất dựa trên đồ thị:** Khi có truy vấn, hệ thống sử dụng [[Knowledge Graph]] để tìm kiếm các thực thể và mối quan hệ liên quan, sau đó trích xuất các đoạn văn bản hoặc thông tin có cấu trúc từ đồ thị.
*   **Cải thiện ngữ cảnh:** Cấu trúc đồ thị giúp cung cấp ngữ cảnh phong phú và có cấu trúc hơn cho [[Large Language Model|LLM]], có khả năng cải thiện chất lượng và độ chính xác của câu trả lời.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
GraphRAG được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Biên dịch tri thức:** Giống như [[Online WiCER]], GraphRAG là một phương pháp biên dịch tri thức. Tuy nhiên, GraphRAG tập trung vào việc xây dựng và sử dụng [[Knowledge Graph]], trong khi [[Online WiCER]] tập trung vào việc quản lý tri thức trong môi trường streaming và chủ động ghim thông tin quan trọng vào [[KV Cache]].
*   **Giả định corpus tĩnh:** Các phương pháp như GraphRAG, [[RAPTOR (RAG)]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống đều giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục.

GraphRAG là một hướng nghiên cứu quan trọng trong việc tận dụng cấu trúc tri thức để nâng cao hiệu suất của [[Retrieval Augmented Generation|RAG]], nhưng nó không trực tiếp giải quyết thách thức của các corpus thông tin động mà [[Streaming Knowledge Compilation]] nhắm đến.

## Cập nhật [2026-07-24]

GraphRAG là một phương pháp tiên tiến kết hợp giữa [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs) và [[Retrieval Augmented Generation]] (RAG truyền thống) nhằm nâng cao khả năng truy xuất dữ liệu phức tạp và tổng hợp thông tin ở cấp độ vĩ mô.

**So sánh với RAG truyền thống:**
*   **[[Retrieval Augmented Generation|RAG truyền thống]]**: Thường chia nhỏ văn bản phẳng thành các đoạn nhỏ, sau đó chuyển đổi chúng thành [[Vector Database|vector]] và thực hiện so khớp độ tương đồng. Phương pháp này gặp khó khăn đáng kể khi xử lý các [[Global Queries]] (câu hỏi mang tính tổng quát) hoặc các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] cần liên kết nhiều thực thể cách xa nhau.
*   **GraphRAG**: Sử dụng [[Large Language Model]] (LLM) để đọc tài liệu, trích xuất cấu trúc thông tin dưới dạng các Thực thể (Nodes) và Mối quan hệ (Edges), sau đó kết nối chúng lại thành một [[Đồ thị tri thức]]. Cách tiếp cận này giúp mô hình hiểu rõ hơn về mối quan hệ ngữ nghĩa và cấu trúc dữ liệu.

**Kiến trúc hoạt động của GraphRAG:**
1.  **[[Entity-Relation Extraction]]**: [[Large Language Model]] trích xuất các Thực thể (Nodes) và Mối quan hệ (Edges) từ tài liệu nguồn.
2.  **Xây dựng [[Đồ thị tri thức]]**: Cấu trúc đồ thị được lưu trữ, thường sử dụng các thư viện như [[NetworkX]] hoặc các Cơ sở dữ liệu Đồ thị chuyên dụng như [[Neo4j]] hay [[FalkorDB]].
3.  **[[Community Detection (GraphRAG)]] và Tóm tắt**: Các thực thể liên quan được gom cụm lại thành các cộng đồng. Sau đó, các báo cáo tóm tắt được tạo ra từ các cụm này để giúp trả lời các [[Global Queries]].
4.  **[[Hybrid Retrieval (GraphRAG)]]**: Kết hợp tìm kiếm vector ngữ nghĩa ([[Semantic Search]]) với duyệt đồ thị để truy vấn thông tin, tận dụng cả ngữ cảnh và cấu trúc liên kết.

**Các công nghệ và thư viện khuyên dùng:**
*   **Frameworks**: [[Microsoft GraphRAG]], [[LlamaIndex]], [[LangChain]].
*   **Cơ sở dữ liệu Đồ thị**: [[Neo4j]], [[FalkorDB]].

## Cập nhật [2026-07-24]

GFM-RAG (Graph Foundation Model for Graph Retrieval) là một hướng nghiên cứu trong lĩnh vực GraphRAG, tập trung vào việc phát triển các mô hình nền tảng (Foundation Models) có khả năng tổng quát hóa (generalize) việc truy xuất thông tin từ [[Knowledge Graph]] qua nhiều miền (domains) khác nhau.

**Mục đích:**
*   **Tổng quát hóa truy xuất đồ thị**: Khắc phục hạn chế của các phương pháp GraphRAG truyền thống thường yêu cầu huấn luyện hoặc tinh chỉnh cho từng miền dữ liệu cụ thể.
*   **Tận dụng cấu trúc đồ thị**: Hiểu và sử dụng hiệu quả cấu trúc phức tạp của đồ thị để truy xuất thông tin chính xác và liên quan.
*   **Cải thiện khả năng suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]]**: Hỗ trợ các truy vấn yêu cầu suy luận qua nhiều nút và cạnh trong đồ thị.

**Cách thức hoạt động:**
GFM-RAG được thiết kế để học các biểu diễn (representations) mạnh mẽ của các nút (nodes) và cạnh (edges) trong đồ thị, cho phép nó thực hiện truy xuất hiệu quả trên các đồ thị mới mà không cần huấn luyện lại từ đầu. Điều này có thể bao gồm:
*   Sử dụng các kỹ thuật [[Architecture Search (LCLM)]] hoặc các kiến trúc [[Transformer (deep learning)]] được điều chỉnh cho dữ liệu đồ thị.
*   Học cách ánh xạ các truy vấn ngôn ngữ tự nhiên vào các đường đi hoặc mẫu (patterns) trong đồ thị.
*   Tích hợp các kỹ thuật như [[Personalized PageRank (PPR)]] hoặc [[Community Detection (GraphRAG)]] để hiểu cấu trúc và mối quan hệ trong đồ thị.

**Ý nghĩa:**
GFM-RAG hứa hẹn sẽ làm cho GraphRAG trở nên dễ tiếp cận và mạnh mẽ hơn cho các ứng dụng [[Enterprise AI]] và các hệ thống [[Knowledge base]] lớn, nơi dữ liệu thường được biểu diễn dưới dạng đồ thị và cần khả năng truy xuất linh hoạt trên nhiều miền.

## Cập nhật [2026-07-24]

GraphRAG là một biến thể của [[Retrieval Augmented Generation]] (RAG) tích hợp [[Knowledge Graph]] (KG) vào quy trình truy xuất và tạo sinh. Thay vì chỉ truy xuất từ các tài liệu văn bản phẳng, GraphRAG tận dụng cấu trúc giàu ngữ nghĩa và các mối quan hệ trong KG để cải thiện khả năng hiểu và suy luận.

**Mục tiêu:**
*   **Suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] (Multi-hop Reasoning):** Giải quyết các truy vấn yêu cầu suy luận qua nhiều bước hoặc nhiều thực thể trong KG.
*   **Hiểu ngữ cảnh sâu sắc:** Tận dụng các mối quan hệ được định nghĩa rõ ràng trong KG để cung cấp ngữ cảnh phong phú hơn cho [[Large Language Model]] (LLM).
*   **Cải thiện độ chính xác:** Giảm [[Hallucination (LLM)]] bằng cách dựa vào thông tin có cấu trúc và đã được xác minh trong KG.

**Các cách tích hợp [[Knowledge Graph]]:**
1.  **Node Connectivity (Kết nối nút):** Truy xuất các nút (thực thể) và các cạnh (mối quan hệ) trực tiếp liên quan đến truy vấn.
2.  **Hierarchical Knowledge (Tri thức phân cấp):** Tận dụng cấu trúc phân cấp trong KG để truy xuất thông tin ở các mức độ chi tiết khác nhau, từ khái niệm tổng quát đến chi tiết cụ thể.
3.  **Multi-hop Reasoning (Suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]]):** Sử dụng các thuật toán duyệt đồ thị (graph [[Thuật toán — Multi-hop & Bandit|traversal]]) để tìm kiếm các đường đi hoặc chuỗi suy luận giữa các thực thể, giúp trả lời các câu hỏi phức tạp.

**Ví dụ về triển khai:**
*   **[[Microsoft GraphRAG]]:** Một khung làm việc tích hợp KG để cải thiện RAG.
*   **GFM-RAG:** Một hướng nghiên cứu về Graph Foundation Model cho truy xuất đồ thị, nhằm tổng quát hóa khả năng truy xuất KG qua nhiều miền.

**Ưu điểm:**
*   Cung cấp khả năng suy luận mạnh mẽ hơn so với RAG truyền thống.
*   Tăng cường khả năng giải thích và minh bạch của câu trả lời.
*   Hữu ích cho các ứng dụng yêu cầu hiểu biết sâu sắc về các mối quan hệ giữa các thực thể, như trong [[Enterprise AI]] hoặc [[Ontology (information science)]].

GraphRAG là một hướng phát triển quan trọng của [[Retrieval Augmented Generation]], đặc biệt trong các lĩnh vực đòi hỏi quản lý tri thức có cấu trúc.

## Cập nhật [2026-07-24]

Các thư viện thực tế phổ biến cho GraphRAG:
- [[Microsoft GraphRAG]] (chính thức, Python)
- [[LlamaIndex]] PropertyGraphIndex
- [[Neo4j]] kết hợp cùng [[LangChain]]/[[LlamaIndex]]

GraphRAG Local Search tập trung vào thực thể và mối quan hệ lân cận trực tiếp. Global Search dựa trên bản tóm tắt cộng đồng (community summaries) để tổng hợp câu trả lời cho các truy vấn tổng quát toàn hệ thống.

## Cập nhật [2026-07-24]

Nguồn bổ sung: Bài viết về GraphRAG từ note tiếng Việt giải thích khái niệm cơ bản về GraphRAG cho người Việt Nam, bao gồm: [[Knowledge Graph]] construction, [[Community structure|community detection]], và so sánh với RAG truyền thống.