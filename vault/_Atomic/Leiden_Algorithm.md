---
created: 2026-05-24
tags: [type/concept, domain/knowledge-graph, domain/graph-theory]
status: review
confidence: medium
related: ["[[Knowledge_Graph]]", "[[GraphRAG]]"]
last_reviewed: 2026-05-25
---
# Leiden Algorithm

## Định nghĩa
Thuật toán phát hiện community trên đồ thị, cải tiến của Louvain, đảm bảo cụm liên thông tốt hơn. Chạy phân cấp → cây community nhiều mức.

## Vì sao quan trọng
GraphRAG dùng Leiden để gom node liên quan thành "thematic cluster", mỗi cụm có summary do LLM sinh — nền cho global search (câu hỏi tổng quát).

## Liên kết
- Áp dụng trên [[Knowledge_Graph]]
- Bước community detection của [[GraphRAG]]
