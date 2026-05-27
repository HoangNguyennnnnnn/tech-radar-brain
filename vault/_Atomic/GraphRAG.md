---
created: 2026-05-23
tags: [type/concept, domain/ai-retrieval, domain/knowledge-graph]
status: evergreen
confidence: high
related: ["[[RAG]]", "[[Knowledge_Graph]]", "[[Leiden_Algorithm]]"]
last_reviewed: 2026-05-28
---
# GraphRAG

## Định nghĩa
Biến thể RAG chèn một lớp knowledge graph: trích entity/relation → phát hiện community (Leiden) → sinh summary cụm → trả lời được cả câu hỏi cục bộ lẫn tổng quát, truy vết nguồn.

## Vì sao quan trọng
Vector RAG yếu với câu hỏi cross-source ("tôi đã học gì về X liên quan đến Y?"). Graph giữ được phụ thuộc topo giữa các nguồn rời rạc nên suy luận đa-hop tốt hơn.

## Liên kết
- Mở rộng [[RAG]] bằng [[Knowledge_Graph]]
- Gom cụm bằng [[Leiden_Algorithm]]
- Là lõi Phase 3 của dự án này
