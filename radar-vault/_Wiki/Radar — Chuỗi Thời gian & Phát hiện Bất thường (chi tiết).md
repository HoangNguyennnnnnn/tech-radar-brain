---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Chuỗi Thời gian & Phát hiện Bất thường — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuỗi Thời gian & Phát hiện Bất thường]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các mô hình [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] đang chuyển hướng từ việc tối ưu sai số dự báo thuần túy sang tối ưu hóa tác động của quyết định kinh doanh/vận hành. Phương pháp DARL post-train các mô hình TSFM (như Moirai 2.0, Chronos-2) trực tiếp trên chi phí của các quyết định (như phân bổ nhân sự, điện năng, tài nguyên mây) thông qua kỹ thuật QGE (quantile-guided exploration), vượt trội hơn tinh chỉnh dự báo chuẩn. Trong bài toán phát hiện bất thường phi giám sát (TSAD), kiến trúc CoMambaAD sử dụng SSD để nắm bắt phụ thuộc chuỗi dài, sau đó dùng ExConv để làm mịn các đặc trưng cục bộ. Bottleneck nén trong module nén-tái tạo ép mô hình chỉ giữ lại cấu trúc bình thường lặp lại, khiến các điểm bất thường tạo ra sai số tái tạo lớn hơn, từ đó nâng cao hiệu quả phát hiện.

---

## Nguồn (2)
- [[2026-12-04_radar_Decision-Aligned_Reinforcement|Decision-Aligned Reinforcement Learning for Time-Series Foundation Models]] · [link](https://arxiv.org/abs/2612.03928) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CoMambaAD_Expanded_Convolution|CoMambaAD: Expanded Convolutional State Space Duality for Multiscale Time Series Anomaly Detection]] · [link](https://arxiv.org/abs/2612.03532) · 📅 Thu, 03 Dec 2026 00:00:00 -0500