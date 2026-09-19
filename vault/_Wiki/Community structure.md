---
aliases: ["Community detection", "Phân cụm cộng đồng", "Cấu trúc cộng đồng", "Non-overlapping community structure"]
source_count: 4
sources:
- '[[Community_structure|Wikipedia: Community structure]]'
- 00_Inbox\Community_structure.md
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
- '[[Community_structure|Community structure]]'
status: review
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Khái niệm trong mạng phức tạp nơi các nút được phân nhóm thành các tập hợp có liên kết nội bộ dày đặc và liên kết thưa thớt giữa các nhóm."
---

# Community structure

Khái niệm cấu trúc cộng đồng trong mạng phức tạp, nơi các nút được phân nhóm thành các tập hợp có liên kết nội bộ dày đặc và liên kết thưa thớt giữa các nhóm.

## Tổng quan về Cấu trúc Cộng đồng
Trong lĩnh vực Complex networks và [[GraphRAG]], một mạng lưới được định nghĩa là có **cấu trúc cộng đồng** (community structure) nếu các nút của nó có thể được nhóm lại một cách dễ dàng thành các tập hợp có liên kết nội bộ dày đặc (densely connected internally) ^{ref:00_Inbox/Community_structure.md#chunk_0}. 

Khi xét đến bài toán tìm kiếm cộng đồng không chồng chéo (non-overlapping community finding), mạng lưới sẽ tự nhiên chia thành các nhóm nút với các kết nối bên trong dày đặc và các kết nối thưa thớt hơn ở giữa các nhóm khác nhau ^{ref:00_Inbox/Community_structure.md#chunk_0}. Về mặt xác suất liên kết, các cặp nút có xu hướng kết nối với nhau cao hơn đáng kể nếu chúng cùng là thành viên của một cộng đồng, và ngược lại, ít có khả năng kết nối hơn nếu chúng không chia sẻ chung cộng đồng ^{ref:00_Inbox/Community_structure.md#chunk_0}.

## Bài toán Tìm kiếm Cộng đồng
Liên quan chặt chẽ đến việc phân rã toàn cục mạng lưới là bài toán **tìm kiếm cộng đồng** (community search). Mục tiêu cốt lõi của bài toán này là tìm ra một cộng đồng cụ thể mà một đỉnh (vertex) cho trước thuộc về ^{ref:00_Inbox/Community_structure.md#chunk_0}, hỗ trợ tối ưu hóa các hệ thống như [[Leiden algorithm]], [[Louvain Community Detection]], và các thuật toán [[Community Detection (GraphRAG)]].

## Liên quan
- [[Knowledge Graph]]
- [[Graph database]]
