---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-21
---

# Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Nghiên cứu tiến hành đánh giá thực tế một đường ống giám sát tự động cho động cơ cảm ứng Baldor-Reliance IDNM3538 chạy qua biến tần VFD. Dữ liệu gia tốc 3 trục từ cảm biến Balluff được truyền qua MQTT/REST về máy tính biên Raspberry Pi 5. Mô hình [[Radar — Suy giảm độ chính xác khi giám sát động cơ VFD trong điều kiện thực tế|1D-CNN]] đạt kết quả rất cao trong cùng một ngày thu thập dữ liệu (95.3% offline, 91.25% online cùng ngày). Tuy nhiên, khi đánh giá ngẫu nhiên xuyên ngày (cross-day validation), hiệu năng mô hình bị suy giảm thảm hại do sự thay đổi phân phối dữ liệu (distribution shift) thực tế. Điều này chỉ ra rằng các mô hình giám sát điều kiện công nghiệp hiện tại quá dễ bị đánh lừa bởi những biến đổi nhỏ của môi trường theo thời gian nếu chỉ huấn luyện trên dữ liệu tĩnh.

---

## Nguồn (1)
- [[2026-12-17_radar_End-to-End_Condition_Monitorin|End-to-End Condition Monitoring of a VFD-Driven Induction Motor Using Commercial IO-Link Vibration Sensors and a 1D Convolutional Neural Network]] · [link](https://arxiv.org/abs/2612.23637) · 📅 Wed, 16 Dec 2026 00:00:00 -0500