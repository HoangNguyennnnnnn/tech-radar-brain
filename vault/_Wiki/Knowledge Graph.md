---
aliases:
- KG
- Knowledge Graph
- Đồ thị tri thức
source_count: 3
sources:
- '[[Knowledge_graph|Wikipedia: Knowledge graph]]'
- '[[Graph_database|Wikipedia: Graph database]]'
- '[[Neo4j|Wikipedia: Neo4j]]'
status: review
summary: Knowledge base dùng mô hình đồ thị (node = thực thể, edge = quan hệ) để biểu
  diễn tri thức liên kết.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-06-22'
---

# Knowledge Graph

**[[Knowledge base]]** dùng mô hình dữ liệu **đồ thị** (node = thực thể: đối tượng/sự kiện/khái
niệm; edge = quan hệ) để biểu diễn và thao tác trên tri thức liên kết. Quan hệ được lưu trực
tiếp nên truy vấn "đi theo cạnh" rất nhanh — nền tảng là một [[Graph_database|graph database]] (vd Neo4j).

Vì các thực thể đã nối sẵn, knowledge graph hợp với câu hỏi **đa-hop** hơn là khớp văn bản bề
mặt — đó là ý tưởng của [[GraphRAG]]. Đối lập về triết lý: dự án này đã **gỡ** tầng graph DB,
chuyển sang [[Personal Knowledge Management]] kiểu wiki markdown liên kết bằng wikilink —
chính nó cũng là một dạng knowledge graph nhẹ (note = node, wikilink = edge), [[Obsidian (software)|Obsidian]] vẽ được bằng Graph View — không cần cài đặt Neo4j phức tạp.

## Nguồn
- [[Knowledge_graph|Wikipedia: Knowledge graph]]
- [[Graph_database|Wikipedia: Graph database]] · [[Neo4j|Wikipedia: Neo4j]]

## Cập nhật [2026-06-21]

Cập nhật: Mặc dù dự án đã gỡ bỏ Neo4j/GraphDB cồng kềnh, nhưng ở dưới nền (VaultFS Local), hệ thống vẫn đang sử dụng SQLite để cache vector và index đồ thị siêu nhẹ. Khẳng định: [[Obsidian (software)|Obsidian]] + SQLite là combo chuẩn cho $0 hạ tầng.

## Liên quan
- [[Awesome LLM Knowledge Bases]]
