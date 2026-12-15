---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Định tuyến mô hình (Model routing) giúp chọn LLM phù hợp nhất cho từng câu hỏi nhằm tối ưu chi phí và chất lượng. Thay vì huấn luyện các bộ dự đoán riêng hoặc dùng text embedding thông thường, MoER tận dụng chính cơ chế chọn expert của mô hình MoE: nếu một câu hỏi kích hoạt các expert chuyên toán trong MoE, nó sẽ được định tuyến đến mô hình LLM chuyên toán bên ngoài. Nhờ đó, [[Radar — Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER|MoER]] quyết định chính xác khi nào cần gọi thêm mô hình lớn hơn để xử lý truy vấn.

---

## Nguồn (1)
- [[2026-12-15_radar_Routers_Route_Routers_Your_MoE|Routers Route Routers: Your MoE's Internal Router Is Secretly an External LLM Router]] · [link](https://arxiv.org/abs/2612.18311) · 📅 Mon, 14 Dec 2026 00:00:00 -0500