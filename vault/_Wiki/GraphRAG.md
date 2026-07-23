---
aliases:
- GraphRAG
- Graph RAG
- RAG đồ thị
source_count: 6
sources:
- '[[Retrieval_augmented_generation]]'
- '[[Knowledge_graph]]'
- '[[PageRank]]'
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- 00_Inbox/2026-05-29_Tim_hieu_ve_GraphRAG_v2.md
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
summary: RAG truy hồi trên knowledge graph thay vì chunk văn bản rời — đi theo quan
  hệ thực thể.
tags:
- domain/knowledge-graph
- type/concept
type: concept
updated: '2026-07-23'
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
2. **Xây đồ thị:** lưu cấu trúc bằng NetworkX hoặc graph DB (Neo4j, FalkorDB).
3. **Phân cụm & tóm tắt ([[Community structure|community detection]], vd [[Leiden algorithm]]):** gom
   thực thể liên quan thành cụm rồi viết báo cáo tóm tắt — trả lời câu hỏi **vĩ mô/global** mà top-k bỏ sót.
4. **Truy hồi hybrid:** trộn [[Semantic Search|tìm vector ngữ nghĩa]] với **duyệt cạnh đồ thị**
   ([[Thuật toán — Multi-hop & Bandit|traversal]]), thay vì chỉ [[Vector Database|vector top-k]] thuần.

> Framework: Microsoft GraphRAG, LlamaIndex, LangChain · Graph DB: Neo4j, FalkorDB.

## Quan hệ với dự án này (LLM-Wiki pivot)

Bản thân Second Brain đã **gỡ tầng GraphRAG/Neo4j** (2026-06-20) vì ở quy mô vừa, một
wiki markdown liên kết tay + index.md là đủ, và rẻ hơn nhiều. GraphRAG vẫn là hướng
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

[[GraphRAG]] là một phương pháp [[Retrieval Augmented Generation|RAG]] sử dụng [[Knowledge Graph]] ([[Knowledge Graph|đồ thị tri thức]]) để cấu trúc và truy xuất thông tin. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một trong những phương pháp biên dịch tri thức liên quan.

**Đặc điểm chính:**
*   **Cấu trúc [[Knowledge Graph]]:** Thay vì truy xuất từ các tài liệu thô, [[GraphRAG]] xây dựng một [[Knowledge Graph]] từ corpus. [[Knowledge Graph]] tổ chức thông tin dưới dạng các thực thể (entities) và mối quan hệ (relationships) giữa chúng.
*   **Truy xuất dựa trên đồ thị:** Khi có truy vấn, hệ thống sử dụng [[Knowledge Graph]] để tìm kiếm các thực thể và mối quan hệ liên quan, sau đó trích xuất các đoạn văn bản hoặc thông tin có cấu trúc từ đồ thị.
*   **Cải thiện ngữ cảnh:** Cấu trúc đồ thị giúp cung cấp ngữ cảnh phong phú và có cấu trúc hơn cho [[Large Language Model|LLM]], có khả năng cải thiện chất lượng và độ chính xác của câu trả lời.

**Liên quan đến [[Streaming Knowledge Compilation]]:**
[[GraphRAG]] được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Biên dịch tri thức:** Giống như [[Online WiCER]], [[GraphRAG]] là một phương pháp biên dịch tri thức. Tuy nhiên, [[GraphRAG]] tập trung vào việc xây dựng và sử dụng [[Knowledge Graph]], trong khi [[Online WiCER]] tập trung vào việc quản lý tri thức trong môi trường streaming và chủ động ghim thông tin quan trọng vào [[KV Cache]].
*   **Giả định corpus tĩnh:** Các phương pháp như [[GraphRAG]], [[RAPTOR (RAG)]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống đều giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục.

[[GraphRAG]] là một hướng nghiên cứu quan trọng trong việc tận dụng cấu trúc tri thức để nâng cao hiệu suất của [[Retrieval Augmented Generation|RAG]], nhưng nó không trực tiếp giải quyết thách thức của các corpus thông tin động mà [[Streaming Knowledge Compilation]] nhắm đến.