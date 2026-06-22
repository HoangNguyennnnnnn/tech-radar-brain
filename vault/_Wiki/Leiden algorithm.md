---
type: concept
tags: [type/concept, domain/ml]
aliases: [Leiden, Thuật toán Leiden]
sources: ["[[Leiden_algorithm|Wikipedia: Leiden algorithm]]"]
updated: 2026-06-22
status: review
source_count: 1
---

# Leiden algorithm

**Leiden algorithm** (Traag et al., ĐH Leiden) là thuật toán **community detection**, cải tiến của
**Louvain**: cùng tối ưu **modularity** để tách cộng đồng, nhưng sửa hai lỗi của Louvain — cụm "kết
nối kém" (poorly connected) và giới hạn độ phân giải (resolution limit).

## Vai trò trong dự án
Hiện thực bước phân cụm của [[GraphRAG]]: tìm [[Community structure]] để viết community report. Đây
chính là thuật toán Microsoft GraphRAG dùng chia cộng đồng trước khi tóm tắt theo cụm.

## Nguồn
- [[Leiden_algorithm|Wikipedia: Leiden algorithm]]
