---
type: concept
tags: [domain/knowledge-graph, type/concept]
sources: ["[[Retrieval_augmented_generation]]", "[[Knowledge_graph]]", "[[PageRank]]"]
updated: 2026-06-20
status: draft
source_count: 3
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
tầm quan trọng". GraphRAG mượn ý tưởng đó (personalized PageRank trên subgraph quanh câu hỏi)
để rerank ngữ cảnh trước khi đưa cho LLM.

## Quan hệ với dự án này (LLM-Wiki pivot)

Bản thân Second Brain đã **gỡ tầng GraphRAG/Neo4j** (2026-06-20) vì ở quy mô vừa, một
wiki markdown liên kết tay + index.md là đủ, và rẻ hơn nhiều. GraphRAG vẫn là hướng
**scale-up** khi kho lớn và câu hỏi multi-hop sâu — lúc đó cân nhắc dựng lại graph layer.

## Nguồn

- [[Retrieval_augmented_generation|Wikipedia: Retrieval-augmented generation]]
- [[Knowledge_graph|Wikipedia: Knowledge graph]]
- [[PageRank|Wikipedia: PageRank]]
