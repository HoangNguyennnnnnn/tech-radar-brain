---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-12
status: draft
source_count: 1
---

# Phân tách dự đoán đường đi và tính khả thi trong đồ thị constrained — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phân tách dự đoán đường đi và tính khả thi trong đồ thị constrained]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Trong dự đoán đường đi trên đồ thị, việc áp bộ lọc (mask) để chặn các nút không thể đi tiếp giúp đảm bảo đầu ra hợp lệ, nhưng lại làm các điểm số logit của nút bị chặn không nhận được gia cố huấn luyện. Nghiên cứu chứng minh rằng nếu ở thời điểm triển khai bộ lọc mask bị lỗi hoặc thiếu, các mô hình huấn luyện dạng "masked" sẽ dự đoán sai lệch nghiêm trọng rơi vào các nút bị cấm. Nhóm tác giả khuyến cáo nên giữ các nút không khả thi trong mục tiêu huấn luyện (full-vocabulary loss) để mô hình tự học được khái niệm "khả thi" từ bản chất trọng số thay vì phụ thuộc hoàn toàn vào bộ lọc cứng bên ngoài.

---

## Nguồn (1)
- [[2026-12-10_radar_Separating_Route_Choice_from_F|Separating Route Choice from Feasibility in Graph-Constrained Path Prediction]] · [link](https://arxiv.org/abs/2612.14134) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
