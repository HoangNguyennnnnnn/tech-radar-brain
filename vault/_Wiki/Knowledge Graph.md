---
type: concept
tags: [domain/ai, type/concept]
sources: ["[[Knowledge_graph|Wikipedia: Knowledge graph]]", "[[Graph_database|Wikipedia: Graph database]]", "[[Neo4j|Wikipedia: Neo4j]]"]
updated: 2026-06-20
status: review
source_count: 3
---
# Knowledge Graph

**Knowledge base** dùng mô hình dữ liệu **đồ thị** (node = thực thể: đối tượng/sự kiện/khái
niệm; edge = quan hệ) để biểu diễn và thao tác trên tri thức liên kết. Quan hệ được lưu trực
tiếp nên truy vấn "đi theo cạnh" rất nhanh — nền tảng là một [[Graph_database|graph database]] (vd Neo4j).

Vì các thực thể đã nối sẵn, knowledge graph hợp với câu hỏi **đa-hop** hơn là khớp văn bản bề
mặt — đó là ý tưởng của [[GraphRAG]]. Đối lập về triết lý: dự án này đã **gỡ** tầng graph DB,
chuyển sang [[Personal Knowledge Management]] kiểu wiki markdown liên kết bằng wikilink —
chính nó cũng là một dạng knowledge graph nhẹ (note = node, wikilink = edge), Obsidian vẽ được. Nếu cần trực quan hóa hoặc hỏi đáp sâu trên Graph này, có thể dùng công cụ AI chuyên dụng như [[Understand-Anything (Graph Tool)]] thay vì cài đặt Neo4j phức tạp.

## Nguồn
- [[Knowledge_graph|Wikipedia: Knowledge graph]]
- [[Graph_database|Wikipedia: Graph database]] · [[Neo4j|Wikipedia: Neo4j]]
