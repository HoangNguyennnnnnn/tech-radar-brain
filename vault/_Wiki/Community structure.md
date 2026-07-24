---
aliases:
- Community detection
- Phân cụm cộng đồng
source_count: 1
sources:
- '[[Community_structure|Wikipedia: Community structure]]'
status: review
summary: 'Hiện tượng node trong mạng phức hợp gom thành cụm: dày liên kết bên trong,
  thưa giữa các cụm.'
tags:
- type/concept
- domain/ml
type: concept
updated: '2026-07-24'
---

# Community structure

Trong mạng phức hợp, **community structure** là khi các node gom được thành **cụm**: dày liên kết
bên trong, thưa giữa các cụm (cho phép cụm chồng lấn). **Community detection** = [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] tìm các
cụm đó dựa trên nguyên tắc: hai node cùng cộng đồng thì dễ có cạnh hơn.

## Vai trò trong dự án
Là **bước 3 của [[GraphRAG]]** (phân cụm + viết báo cáo tóm tắt cụm) → trả lời câu hỏi **vĩ mô/global**
mà top-k đoạn rời bỏ sót. Thuật toán hay dùng: [[Leiden algorithm]]. Bản thân [[Knowledge Graph]] và
đồ thị wiki ([[Obsidian (software)|Obsidian]] Graph View) cũng tự nhiên có cấu trúc cộng đồng.

## Nguồn
- [[Community_structure|Wikipedia: Community structure]]

## Liên quan
- [[NetworkX]]
- [[Community Detection (GraphRAG)]]