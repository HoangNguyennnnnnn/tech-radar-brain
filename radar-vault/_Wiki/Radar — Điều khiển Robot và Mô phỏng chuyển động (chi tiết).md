---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-18'
---

# Điều khiển Robot và Mô phỏng chuyển động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển Robot và Mô phỏng chuyển động]] · 1 nguồn · 🗓 2026-08-13

## Tổng hợp đầy đủ

- **GR00T-WholeBodyControl (Bài 41)**: Kho mã nguồn của NVIDIA chứa các mô hình và kịch bản huấn luyện cho robot humanoid. Nền tảng này hỗ trợ bộ điều khiển decoupled WBC (RL cho thân dưới, IK cho thân trên) được sử dụng trong các mẫu robot NVIDIA GR00T N1.5, N1.6 và [[Radar — Điều khiển Robot và Mô phỏng chuyển động|GEAR-SONIC]].
- **[[Radar — Điều khiển chuyển động và thao tác toàn thân cho robot dạng người|SONIC]] & [[Radar — Điều khiển Robot và Mô phỏng chuyển động|MotionBricks]]**: Phiên bản SONIC v1.1 hỗ trợ vận hành từ xa 3 điểm và thực thi VLA. Dự án cũng tích hợp MotionBricks - một mô hình tạo ẩn thời gian thực (real-time latent generative model) phục vụ điều khiển chuyển động tương tác trong hoạt họa và robot.
- **Vận hành từ xa**: Cung cấp tài liệu thiết lập CloudXR/DeviceIO trong tiến trình (in-process) và phát hành checkpoint SONIC độ trễ thấp sử dụng cơ chế nhìn trước 4 khung hình tham chiếu SMPL để tăng độ nhạy khi điều khiển.

## Nguồn (1)
- [[2026-08-11_radar_NVlabsGR00T-WholeBodyControl|NVlabs/GR00T-WholeBodyControl]] · [link](https://github.com/NVlabs/GR00T-WholeBodyControl)

## Liên quan
- [[Radar — Điều khiển chuyển động và thao tác toàn thân cho robot dạng người]]
- [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]]