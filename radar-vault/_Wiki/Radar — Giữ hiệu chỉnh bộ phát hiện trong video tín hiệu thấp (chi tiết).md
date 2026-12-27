---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-27
---

# Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu chỉ ra tác động tiêu cực của các phương pháp tự thích ứng tên miền không cần dữ liệu nguồn ([[REUNION (phát hiện vật thể thời tiết xấu không cần dữ liệu nguồn)|source-free domain adaptation]]): dù nâng cao điểm phát hiện lý thuyết, chúng làm sai lệch thang độ tin cậy của mô hình, dẫn tới hệ thống theo dõi vật thể (tracker) hoạt động kém hiệu quả. Giải pháp được giới thiệu giữ cho độ tin cậy của mô hình ổn định qua các khung hình liên tiếp, kết hợp thêm dữ liệu [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số|đếm]] thô để duy trì khả năng định vị và bám bắt chính xác trong môi trường nhiễu.

---

## Nguồn (1)
- [[2026-12-23_radar_Calibration-Preserving_Source-|Calibration-Preserving Source-Free Detector Adaptation for Detection and Tracking in Low-SNR Video]] · [link](https://arxiv.org/abs/2612.31701) · 📅 Tue, 22 Dec 2026 00:00:00 -0500