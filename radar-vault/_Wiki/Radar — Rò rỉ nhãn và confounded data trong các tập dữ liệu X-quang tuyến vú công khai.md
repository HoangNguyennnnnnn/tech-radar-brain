---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- KAU-BCMD
- CMMD
- CBIS-DDSM
- Label Leakage
- Pre-training Gate
- Mammography
updated: '2026-12-27'
status: draft
source_count: 1
---

# Rò rỉ nhãn và confounded data trong các tập dữ liệu X-quang tuyến vú công khai

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Dữ liệu X-quang tuyến vú công khai chứa thông tin phi chẩn đoán (như hình học ảnh, cấu trúc tiệp, tiền tố file) làm rò rỉ nhãn bệnh lý. · 🗓 2026-12-27
- Mô hình đạt độ chính xác ảo (AUC lên tới 1.0000) chỉ bằng việc đọc thông tin hình học hoặc định danh tệp thay vì học tri thức chẩn đoán hình ảnh. · 🗓 2026-12-27
- Gây lệch lạc kết quả nghiên cứu y tế AI khi sử dụng các tập dữ liệu tiêu chuẩn. · 🗓 2026-12-27

## Điểm chính

- Áp dụng cổng kiểm soát tiền huấn luyện (pre-training gate) trên 6 tập dữ liệu X-quang tuyến vú với ngưỡng ngưng AUC 0.60.
- Tập KAU-BCMD: Chỉ dựa vào yếu tố hình học ảnh đã dự đoán đúng phân loại BI-RADS với AUC 1.0000 (bản cục bộ) và 0.979 (bản Kaggle).
- Tập CMMD: Tiền tố thư mục con dự đoán khả năng ung thư đạt AUC 0.7753; thứ tự định danh đạt AUC 0.9926.
- Tập CBIS-DDSM vượt ngưỡng dừng hình học với AUC trung bình 0.654 qua 20 lần chia.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rò rỉ nhãn và confounded data trong các tập dữ liệu X-quang tuyến vú công khai (chi tiết)|Rò rỉ nhãn và confounded data trong các tập dữ liệu X-quang tuyến vú công khai — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Label_leakage_through_file_hea|Label leakage through file headers: geometry and batch confounds in public mammography datasets, and a pre-training acceptance gate]] · [link](https://arxiv.org/abs/2611.32899) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cardio4D- Mô hình nền tảng 4D cho chụp cộng hưởng từ tim]]