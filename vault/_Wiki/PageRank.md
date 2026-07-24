---
source_count: 1
sources:
- 00_Inbox\PageRank.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# PageRank

Nguồn Wikipedia bổ sung: PageRank (Larry Page & Sergey Brin, 1998) là thuật toán xếp hạng trang web dựa trên cấu trúc link. Mỗi link incoming = 1 phiếu bầu, trọng số phiếu phụ thuộc PageRank của trang trỏ đến. Công thức: PR(A) = (1-d) + d × Σ(PR(Ti)/C(Ti)). Damping factor d thường = 0.85. Ứng dụng ngoài web: citation analysis, social networks, biological networks.