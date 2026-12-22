---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Omega-1B", "Whole-Book Prediction", "Exact Recall", "RWKV-7", "BPB Metric", "Context History"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Đánh giá năng lực dự báo toàn bộ cuốn sách (whole-book prediction) và khả năng nhớ lại chính xác của Omega-1B - mô hình chỉ duy trì 2 KiB trạng thái lịch sử cho mỗi luồng.
- Khi huấn luyện từ 2 tỷ đến 10 tỷ mục tiêu tiếp nối, tổn thất gộp (pooled loss) giảm từ 2.71052 xuống 2.33277 bits per byte (BPB) trên 100 cuốn sách test PG-19.
- Tất cả các cuốn sách kiểm thử đều ghi nhận sự cải thiện về độ chính xác dự báo.
- Thay đổi một chữ số tại vị trí 4.096 token trước truy vấn làm thay đổi phân phối đầu ra trong tất cả 144 cặp dữ liệu tổng hợp.
- Trong thử nghiệm so sánh 6 mô hình quy mô 2.55 triệu tham số, Omega và RWKV-7 đạt hai chỉ số BPB thấp nhất (2.6121 và 2.6532).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B (chi tiết)|Khả năng dự báo và ghi nhớ toàn bộ văn bản của mô hình Omega-1B — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Evaluating_Tranquillitatis_in_|Evaluating Tranquillitatis in Omega-1B: Whole-Book Prediction and Exact Recall with 2 KiB of State per Stream]] · [link](https://arxiv.org/abs/2612.29956) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
