---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-21
status: draft
source_count: 1
---

# Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Khi triển khai ở môi trường chưa từng biết đến, robot định vị mục tiêu vật thể thường thất bại nếu trọng số chính sách bị đóng đóng đinh. TTT-E2E giải quyết thách thức này bằng cách biến quá trình triển khai thành học liên tục. Hệ thống chỉ yêu cầu tín hiệu can thiệp tối thiểu từ DAgger mỗi khi tác vụ thất bại. Thông qua việc tối ưu hóa khả năng học nhanh (meta-learning) ở giai đoạn huấn luyện ban đầu, TTT-E2E cho phép mô hình tự cập nhật trọng số trực tuyến cực kỳ hiệu quả mà không cần lưu trữ lại lượng lớn dữ liệu hay thêm cảm biến đắt tiền.

---

## Nguồn (1)
- [[2026-12-19_radar_End-to-End_Test-Time_Training_|End-to-End Test-Time Training for Object Navigation]] · [link](https://arxiv.org/abs/2612.27496) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
