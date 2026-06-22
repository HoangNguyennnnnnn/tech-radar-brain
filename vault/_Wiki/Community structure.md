---
type: concept
tags: [type/concept, domain/ml]
aliases: [Community detection, Phân cụm cộng đồng]
sources: ["[[Community_structure|Wikipedia: Community structure]]"]
updated: 2026-06-22
status: review
source_count: 1
---

# Community structure

Trong mạng phức hợp, **community structure** là khi các node gom được thành **cụm**: dày liên kết
bên trong, thưa giữa các cụm (cho phép cụm chồng lấn). **Community detection** = thuật toán tìm các
cụm đó dựa trên nguyên tắc: hai node cùng cộng đồng thì dễ có cạnh hơn.

## Vai trò trong dự án
Là **bước 3 của [[GraphRAG]]** (phân cụm + viết báo cáo tóm tắt cụm) → trả lời câu hỏi **vĩ mô/global**
mà top-k đoạn rời bỏ sót. Thuật toán hay dùng: [[Leiden algorithm]]. Bản thân [[Knowledge Graph]] và
đồ thị wiki ([[Obsidian (software)|Obsidian]] Graph View) cũng tự nhiên có cấu trúc cộng đồng.

## Nguồn
- [[Community_structure|Wikipedia: Community structure]]
