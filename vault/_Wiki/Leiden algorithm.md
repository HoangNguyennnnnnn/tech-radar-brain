---
aliases:
- Leiden
- Thuật toán Leiden
source_count: 2
sources:
- '[[Leiden_algorithm|Wikipedia: Leiden algorithm]]'
- 00_Inbox\Leiden_algorithm.md
status: review
summary: Thuật toán community detection tối ưu modularity, cải tiến Louvain (sửa lỗi
  cụm kết nối kém).
tags:
- type/concept
- domain/ml
type: concept
updated: '2026-07-24'
---

# Leiden algorithm

**Leiden algorithm** (Traag et al., ĐH Leiden) là [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] **[[Community structure|community detection]]**, cải tiến của
**Louvain**: cùng tối ưu **modularity** để tách cộng đồng, nhưng sửa hai lỗi của Louvain — cụm "kết
nối kém" (poorly connected) và giới hạn độ phân giải (resolution limit).

## Vai trò trong dự án
Hiện thực bước phân cụm của [[GraphRAG]]: tìm [[Community structure]] để viết community report. Đây
chính là thuật toán Microsoft [[GraphRAG]] dùng chia cộng đồng trước khi tóm tắt theo cụm.

## Nguồn
- Wikipedia: Leiden algorithm

## Liên quan
- [[Community Detection (GraphRAG)]]

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Leiden algorithm (Traag et al., 2019) là cải tiến của Louvain algorithm cho [[Community structure|community detection]]. Sửa lỗi badly-connected communities của Louvain bằng thêm bước refinement. Đảm bảo mọi community đều well-connected. Tối ưu hóa modularity. Nhanh hơn Louvain trên nhiều trường hợp. Được dùng rộng rãi trong [[GraphRAG]] (Microsoft).