---
aliases:
- Domain Adaptation
- Low-SNR Video
- Detector Calibration
- Self-Training
- Tracking
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-27'
---

# Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Chỉ ra hiện tượng tự huấn luyện (self-training) trong thích ứng tên miền làm tăng điểm tin cậy ảo, khiến bộ phát hiện bị mất hiệu chỉnh (miscalibration).
- Việc mất hiệu chỉnh khiến các ngưỡng theo dõi (tracking thresholds) đặt trước trở nên vô hiệu trên video có tỷ số tín hiệu/nhiễu thấp (low-SNR).
- Đề xuất phương pháp tự huấn luyện cải tiến dựa trên tính nhất quán thời gian (temporal persistence) để giữ nguyên phân phối độ tin cậy gốc.
- Bổ sung tín hiệu nhãn [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số|đếm]] yếu giúp gia tăng hiệu năng phát hiện (mAP50) và theo dõi (HOTA).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp (chi tiết)|Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Calibration-Preserving_Source-|Calibration-Preserving Source-Free Detector Adaptation for Detection and Tracking in Low-SNR Video]] · [link](https://arxiv.org/abs/2612.31701) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bộ dữ liệu LADS đếm đối tượng trong video Sonar tín hiệu thấp (chi tiết)]]
- [[Radar — Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn]]
- [[Radar — Phương pháp điều hòa Ordered CESE cho bộ thích ứng chuyên gia thị giác]]
- [[Radar — StateFlow- Mô hình hóa trạng thái ngoài tầm nhìn trong Video World Model]]
- [[Radar — Chặn hạ cho lỗi hiệu chỉnh lượng hóa trọng số mạng nơ-ron sau huấn luyện]]