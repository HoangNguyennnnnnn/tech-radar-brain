---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-04
status: draft
source_count: 2
---

# AI Địa không gian & Quan sát Trái đất — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Địa không gian & Quan sát Trái đất]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Dữ liệu quan sát Trái đất (EO) có tính chất bất đẳng hướng cao về độ phân giải, phổ quang học và chu kỳ thời gian. Mô hình HeteroMix giải quyết thách thức này bằng cách dùng các mô tả vật lý (metadata) để định tuyến token và chuyên gia (expert) động trong bộ mã hóa Transformer chung, giúp chia sẻ tri thức liên cảm biến nhưng giữ được đặc trưng riêng biệt. Mô hình được tiền huấn luyện trên tập HeteroST-100M gồm 100 triệu mảnh ảnh đa độ phân giải. Về tính diễn giải, GCA quy đổi Gradient kỳ vọng theo các vectơ khái niệm địa không gian (GCVs) được chuẩn hóa. Thử nghiệm trên 5 GFM chỉ ra rằng chỉ cần từ 4 đến 9 khái niệm địa không gian đã có thể giải thích được 78–95% biến thiên dự đoán hồi quy và 71–88% biến thiên dự đoán phân loại.

---

## Nguồn (2)
- [[2026-12-04_radar_How_Not_What_Attributing_Downs|How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings]] · [link](https://arxiv.org/abs/2612.03331) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_HeteroMix_A_Metadata-Condition|HeteroMix: A Metadata-Conditioned Mixture-of-Experts Foundation Model for Heterogeneous Earth Observation]] · [link](https://arxiv.org/abs/2612.03257) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
