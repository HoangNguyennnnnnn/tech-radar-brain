---
source_count: 1
sources:
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kỹ thuật gom cụm các thực thể có liên kết chặt chẽ trong đồ thị tri thức để hỗ trợ trả lời các truy vấn vĩ mô."
aliases: []
---

# Community Detection (GraphRAG)

Community Detection (GraphRAG) là một kỹ thuật được áp dụng trong kiến trúc [[GraphRAG]] để nhận diện và gom cụm các Thực thể (Nodes) có mối liên hệ chặt chẽ với nhau trong một [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs).

**Mục đích trong [[GraphRAG]]:**
*   **Tóm tắt thông tin**: Bằng cách nhóm các thực thể liên quan, hệ thống có thể tạo ra các báo cáo tóm tắt hoặc cái nhìn tổng quan về một chủ đề cụ thể.
*   **Trả lời [[Global Queries]]**: Kỹ thuật này đặc biệt hữu ích để giải quyết các câu hỏi vĩ mô hoặc tổng quát, vốn yêu cầu tổng hợp thông tin từ nhiều phần khác nhau của đồ thị. Thay vì duyệt từng thực thể riêng lẻ, hệ thống có thể tập trung vào các cụm cộng đồng để tìm kiếm câu trả lời hiệu quả hơn.

Đây là một bước quan trọng trong quy trình hoạt động của [[GraphRAG]], giúp chuyển đổi dữ liệu đồ thị phức tạp thành thông tin dễ hiểu và có thể truy vấn ở cấp độ cao hơn.

## Liên quan
- [[Graph database]]
- [[Louvain Community Detection]]
- [[Knowledge base]]
- [[Named entity recognition]]
- [[Ontology (information science)]]
- [[Microsoft GraphRAG]]
- [[Leiden algorithm]]
- [[Community structure]]
- [[Entity-Relation Extraction]]