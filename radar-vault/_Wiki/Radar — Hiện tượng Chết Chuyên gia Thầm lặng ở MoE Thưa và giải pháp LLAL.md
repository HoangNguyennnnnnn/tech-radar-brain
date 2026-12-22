---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Sparse MoE
- Silent Expert Death
- LLAL
- Loss Function
- Routing Balance
- Pre-Norm Dilution
updated: '2026-12-22'
status: draft
source_count: 1
---

# Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Các mô hình MoE thưa (Sparse Mixture-of-Experts) có thể bị vỡ hoặc vô hiệu hóa toàn bộ các hàng chuyên gia (expert banks) ở các lớp dưới trong quá trình tiền huấn luyện. · 🗓 2026-12-15
- Sự cố này xảy ra một cách thầm lặng: đường cong loss tổng thể vẫn giảm đều và các bộ định tuyến (router) vẫn báo cân bằng tải ảo. · 🗓 2026-12-15

## Điểm chính

- Tác nhân gây lỗi là tình trạng "đói chú ý" (attention starvation) kết hợp với sự pha loãng gradient của cấu trúc Pre-Norm.
- Đề xuất giải pháp LLAL (Language Modeling Loss as an Auxiliary Loss): gắn tạm thời một tổn thất dự đoán token tiếp theo vào lớp MoE đầu tiên trong giai đoạn đầu huấn luyện.
- LLAL chỉ tăng chưa đến 0.4% FLOPs khi huấn luyện, 0 tham số vĩnh viễn và 0 chi phí suy luận.
- Tăng hiệu quả tính toán lên 1.20x theo Scaling Law, nâng cao độ chính xác downstream trên các mô hình lên tới 180B tham số.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL (chi tiết)|Hiện tượng Chết Chuyên gia Thầm lặng ở MoE Thưa và giải pháp LLAL — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Starved_by_Attention_Mitigatin|Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss]] · [link](https://arxiv.org/abs/2612.17604) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hệ thống MINT giám sát nội tại mô hình trong huấn luyện phân tán]]
- [[Radar — Định tuyến LLM bằng kích hoạt chuyên gia nội bộ MoER]]