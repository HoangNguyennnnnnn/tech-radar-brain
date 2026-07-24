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

**GraphRAG** (Graphs + Retrieval-Augmented Generation) là sự kết hợp giữa [[Knowledge Graph]] (Đồ thị tri thức) và RAG truyền thống ([[Retrieval-Augmented Generation]]) để nâng cao khả năng truy xuất dữ liệu phức tạp và tổng hợp thông tin ở mức độ vĩ mô, khắc phục các hạn chế của việc tìm kiếm trên các chunk văn bản phẳng rời rạc.

## Vì sao cần đồ thị (Graph) so với RAG truyền thống

Trong [[Retrieval-Augmented Generation|RAG truyền thống]] (Naive RAG), mô hình hoạt động theo công thức:
$$y = \text{LLM}([D_q, q])$$
Trong đó $D_q = \text{top-k}$ chunks dựa trên [[Cosine similarity]].

Phương pháp này chia nhỏ văn bản phẳng thành các đoạn nhỏ, chuyển đổi chúng thành vector và thực hiện so khớp độ tương đồng, dẫn đến các hạn chế:
- **Hạn chế của Naive RAG:** Hiểu truy vấn nông (shallow query understanding), nhiễu truy xuất (retrieval noise), và đường ống cứng nhắc (rigid pipeline).
- Gặp khó khăn đáng kể khi xử lý các câu hỏi mang tính tổng quát toàn hệ thống hoặc các câu hỏi đa bước ([[2WikiMultiHopQA (Benchmark)|multi-hop]]) cần liên kết nhiều thực thể cách xa nhau do thông tin cần thiết nằm rải rác ở nhiều tài liệu khác nhau.
- Nhiễu hoặc thông tin dư thừa chen vào top-k đẩy các tài liệu chứa tín hiệu thực sự ra ngoài.

[[Knowledge Graph]] nối sẵn các thực thể liên quan qua các cạnh đồ thị (entity → relation → entity), ít phụ thuộc vào việc đoạn văn có gần nghĩa bề mặt hay không, từ đó cung cấp ngữ cảnh có cấu trúc phong phú hơn cho LLM và giảm thiểu hallucination.

## Kiến trúc hoạt động (4 bước theo Microsoft GraphRAG)

1. **Trích xuất thực thể & quan hệ ([[Entity-Relation Extraction]]):** LLM quét dữ liệu thô, đọc tài liệu nguồn để trích xuất các **node** (thực thể) và **edge** (quan hệ/mối liên kết).
2. **Xây dựng đồ thị:** Lưu trữ cấu trúc đồ thị bằng các thư viện như `NetworkX` hoặc các cơ sở dữ liệu đồ thị chuyên dụng như `Neo4j` hay `FalkorDB`.
3. **Phân cụm & tóm tắt ([[Community Detection (GraphRAG)]] / [[Community structure|community detection]]):** Gom các thực thể liên quan lại thành các cụm (cộng đồng) bằng thuật toán Leiden (Leiden algorithm). Sau đó, các báo cáo tóm tắt (community summaries) được tạo ra từ các cụm này để giúp trả lời các truy vấn vĩ mô (Global Queries) mà tìm kiếm top-k thông thường bỏ sót.
4. **Truy hồi hybrid (Truy vấn Kết hợp):** Kết hợp tìm kiếm vector ngữ nghĩa với duyệt đồ thị để truy vấn thông tin, tận dụng cả ngữ cảnh và cấu trúc liên kết.

## Các phương thức truy xuất và tích hợp Knowledge Graph

### 1. Phân loại theo phạm vi truy vấn
- **Local Search:** Tập trung vào các thực thể và mối quan hệ lân cận trực tiếp với truy vấn (thích hợp cho câu hỏi chi tiết về một thực thể cụ thể).
- **Global Search:** Dựa trên các bản tóm tắt cộng đồng (community summaries) để tổng hợp câu trả lời cho các truy vấn tổng quát toàn hệ thống.

### 2. Các cách tích hợp đồ thị tri thức
- **Node Connectivity (Kết nối nút):** Truy xuất các nút (thực thể) và các cạnh (mối quan hệ) trực tiếp liên quan đến truy vấn.
- **Hierarchical Knowledge (Tri thức phân cấp):** Tận dụng cấu trúc phân cấp trong KG để truy xuất thông tin ở các mức độ chi tiết khác nhau, từ khái niệm tổng quát đến chi tiết cụ thể.
- **Multi-hop Reasoning (Suy luận đa bước):** Sử dụng các thuật toán duyệt đồ thị (graph traversal) để tìm kiếm các đường đi hoặc chuỗi suy luận giữa các thực thể, giúp trả lời các câu hỏi phức tạp.

## Xếp hạng theo tầm quan trọng

Khi một câu hỏi chạm đến nhiều node, hệ thống cần xác định node nào quan trọng hơn để ưu tiên đưa vào ngữ cảnh. Thuật toán [[PageRank]] giải quyết bài toán này bằng cách đếm số lượng và chất lượng liên kết tới một node để ước lượng tầm quan trọng. GraphRAG mượn ý tưởng đó dưới dạng Personalized PageRank (PPR) trên subgraph xoay quanh câu hỏi để tái xếp hạng (rerank) ngữ cảnh trước khi chuyển cho LLM.

## Quan hệ với dự án này (LLM-Wiki pivot)

Bản thân Second Brain đã **gỡ tầng GraphRAG** (2026-06-20) vì ở quy mô vừa, một wiki markdown liên kết tay kết hợp với [[Wiki Index]] là đủ hiệu quả và tiết kiệm chi phí hơn nhiều. GraphRAG vẫn là hướng **scale-up** phù hợp khi kho dữ liệu phình to và các câu hỏi multi-hop trở nên quá sâu — lúc đó việc dựng lại graph layer sẽ được cân nhắc.

## Liên quan đến Streaming Knowledge Compilation

Trong nghiên cứu về [[Streaming Knowledge Compilation]], GraphRAG được xếp vào nhóm các phương pháp biên dịch tri thức liên quan.
- **Giả định corpus tĩnh:** Các phương pháp như GraphRAG, RAPTOR và WiCER truyền thống đều giả định một corpus tĩnh. 
- **Sự khác biệt:** [[Streaming Knowledge Compilation]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục (dynamic) trong môi trường streaming và chủ động ghim thông tin quan trọng vào KV Cache. GraphRAG không trực tiếp giải quyết thách thức của các corpus thông tin động này.

## Công nghệ và thư viện phổ biến
- **Frameworks:** Microsoft GraphRAG (chính thức từ Microsoft, viết bằng Python), LlamaIndex (sử dụng PropertyGraphIndex), LangChain.
- **Cơ sở dữ liệu Đồ thị (Graph DB):** Neo4j, FalkorDB.

## Tiến trình tiến hóa công nghệ
[[Retrieval-Augmented Generation]] → [[Advanced RAG]] → Modular RAG → GraphRAG → [[Agentic RAG]] (Graph-Based Agentic RAG). Xem thêm tại [[Bản đồ — Các biến thể RAG SOTA]].

## Các nghiên cứu và công cụ mở rộng
- **GFM-RAG:** Hướng tiếp cận sử dụng Graph Foundation Model cho graph retrieval để tổng quát hóa (generalize) qua nhiều miền dữ liệu (https://alphaxiv.org/abs/2502.01113).
- **GraphRAG Paper:** Nghiên cứu gốc về tích hợp đồ thị tri thức vào RAG (https://alphaxiv.org/abs/2506.05690).

## Liên quan
- [[Enterprise AI]]
- [[Corrective RAG]]
- [[Cache-Augmented Generation (CAG)]]
- [[Chunk Compression (RAG)]]

## Cập nhật [2026-07-24]

## Bổ sung định lượng từ nguồn

## Links
- https://alphaxiv.org/abs/2407.21059 (Modular RAG)
- https://alphaxiv.org/abs/2501.09136 (Agentic RAG)
- https://alphaxiv.org/abs/2506.05690 (Graph RAG)
- https://alphaxiv.org/abs/2502.01113 (GFM-RAG)
- https://alphaxiv.org/abs/2602.03442 (A-RAG)
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 (HM-RAG)
- https://alphaxiv.org/abs/2503.12759 (RAG-RL)
- https://alphaxiv.org/abs/2601.02993 (Stable-RAG)
- https://alphaxiv.org/abs/2505.03275 (RAG-MCP)
- https://alphaxiv.org/abs/2604.18509 (MASS-RAG)

Streaming Knowledge Compilation: Proactive
Materiality-Scored Pinning for Time-Evolving LLM
Wikis
Juan M. Huerta
Zinnia Tech Solutions
600 Steamboat Road
Greenwich, CT 06830, USA
juan.huerta@zinnia.com
Abstract
LLM wiki systems compile knowledge into pre-filled KV caches for efficient infer-
ence, but assume a static corpus—an assumption that fails whenever the underlying
information landscape evolves continuously. We formalizeStreaming Knowledge
Compilation: given a document stream, a fixed token budget, and future queries un-
known at ingestion time, maintain a compiled wiki that minimizes cumulative regret
against an offline oracle with perfect foresight. The enabling insight is amateriality
signal ϕt(k, n)∈[0,1] that scores the informational importance of document n for
entity k at time t and acts as a surrogate for query relevance, permitting proactive
pinning before queries arrive; we prove an O(√TlogK) regret bound where the
prediction-error term ε=E[|ϕ t − ˆϕt|] is the only domain-specific quantity. We
instantiate the framework in two domains:finance, where ϕt is abnormal stock
volatility predicted by a frozen Llama 3.1 8B classification head (AUROC = 0.728
on 76K articles, strict temporal split; 1.49× higher realized forward volatility for
predicted-material articles); andWikipedia, where ϕt is the Abnormal Edit Ratio
(AER), a cross-sectionally normalized edit velocity—demonstrating that the same
algorithm generalizes to non-financial streaming corpora under a different signal.
End-to-end QA evaluation on 173 matched pairs (finance) and 119 matched pairs
(Wikipedia) reveals a pervasive LLM-as-judge confound on post-training facts, es-
tablishing that regret analysis—not absolute QA scores—is the reliable evaluation
metric for compiled knowledge systems. Finance cumulative regret converges to
−20.0 (−0.12/step); Wikipedia regret is +16.0 (+0.13/step), with positive sign
confirming that Wikipedia edit content is genuinely post-training—richer context
consistently improves scores (No Wiki 3.80 vs. Oracle 4.74)—eliminating the
confound present in the finance evaluation. The predictive CEGAR formalization
and O(√TlogK) guarantee apply to any domain where knowledge gaps can be
predicted from streaming signals.
1 Introduction
The emergence of