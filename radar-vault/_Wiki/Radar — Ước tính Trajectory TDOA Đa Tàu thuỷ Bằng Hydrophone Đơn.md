---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- TDOA Estimation
- Single-Hydrophone
- Underwater Acoustics
- AIS Prior
- Lloyd's-Mirror Interference
- Cepstral Analysis
updated: '2026-12-27'
status: draft
source_count: 1
---

# Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Giải quyết bài toán tách và định vị quỹ đạo chênh lệch thời gian sóng đến (TDOA) của nhiều tàu thủy cùng lúc chỉ bằng 1 đầu thu thủy âm (single-hydrophone).
- Tận dụng tín hiệu AIS từ một tàu báo cáo để làm tri thức tiền định (prior) hình bản đồ nhiệt Gaussian.
- Kết hợp phổ Cepstrum của tín hiệu nhiễu xạ Lloyd's-Mirror với bản đồ nhiệt AIS làm đầu vào 2 kênh cho mạng Encoder-Decoder.
- Đạt sai số tuyệt đối chuẩn hóa (NMAE) chỉ từ 6% đến 12% trong cả vùng nước sâu và vùng nước nông khi tỷ lệ tín hiệu trên nhiễu SNR đạt 20 dB.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn (chi tiết)|Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Single-Hydrophone_Multi-Vessel|Single-Hydrophone Multi-Vessel TDOA Estimation Using AIS-Derived Information under Lloyd's-Mirror Interference]] · [link](https://arxiv.org/abs/2612.26188) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp]]
- [[Radar — Suy giảm Độ Chính xác Dự báo Đại dương của AI Khi Xảy ra Thời tiết Cực đoan]]