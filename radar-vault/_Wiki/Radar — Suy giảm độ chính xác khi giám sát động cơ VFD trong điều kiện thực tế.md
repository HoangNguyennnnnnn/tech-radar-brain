---
aliases:
- VFD Induction Motor
- 1D-CNN
- Condition Monitoring
- Distribution Shift
- IO-Link
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: 2026-12-21
---

# Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-21

## Vấn đề

- Độ chính xác mô hình sụt giảm nghiêm trọng từ 90.3% (offline) xuống 53.0% khi kiểm thử thực tế xuyên ngày (cross-day), xuất hiện hiện tượng sụp đổ phân lớp (collapse) và dịch chuyển lớp tiên đoán lên cao. · 🗓 2026-12-21
- Mẫu dữ liệu rung động giữa các ngày thay đổi do yếu tố môi trường/nhiệt độ, khiến mô hình 1D-CNN học trên dữ liệu ngắn hạn bị suy biến nặng khi triển khai trực tuyến thời gian thực. · 🗓 2026-12-21

## Điểm chính

- Thử nghiệm quy trình giám sát trạng thái động cơ cảm ứng VFD dùng cảm biến rung động commercial IO-Link và mô hình 1D-CNN (12,591 tham số).
- Mô hình đạt độ chính xác 95.3% trên tập kiểm thử phân đoạn cùng ngày và suy luận cực nhanh trên Raspberry Pi 5 (6.61 ms).
- Khi kiểm chứng trực tuyến xuyên ngày (cross-day validation) trên 16 trạng thái vận hành, độ chính xác sụt giảm xuống còn 53.0% ([[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|macro]] F1 = 0.475).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế (chi tiết)|Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_End-to-End_Condition_Monitorin|End-to-End Condition Monitoring of a VFD-Driven Induction Motor Using Commercial IO-Link Vibration Sensors and a 1D Convolutional Neural Network]] · [link](https://arxiv.org/abs/2612.23637) · 📅 Wed, 16 Dec 2026 00:00:00 -0500