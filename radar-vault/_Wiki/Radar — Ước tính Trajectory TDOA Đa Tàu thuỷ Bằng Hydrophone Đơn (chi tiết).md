---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ước tính Trajectory TDOA Đa Tàu thuỷ Bằng Hydrophone Đơn]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Việc theo dõi tàu thuyền dưới nước bằng 1 hydrophone duy nhất dựa trên hiện tượng giao thoa sóng bề mặt (Lloyd's-Mirror) vốn chỉ làm được với các tàu đơn lẻ. Khi có nhiều tàu cùng di chuyển, âm thanh đè lên nhau gây nhiễu loạn nghiêm trọng. 
Nghiên cứu đưa ra giải pháp cho kịch bản quan sát một phần: trong 2 tàu di chuyển, một tàu có phát tín hiệu vị trí AIS công khai và một tàu "im lặng". Bằng cách biến đổi phổ âm thanh sang miền quefrency (cepstral analysis), hệ thống tạo ra bản đồ nhiệt tiền định cho tàu phát AIS. Mạng mạng thần kinh phân đoạn hình ảnh sẽ dựa vào kênh tiền định này để lọc bỏ tín hiệu của tàu đã biết, từ đó trích xuất chính xác 100% quỹ đạo di chuyển TDOA của tàu "im lặng" còn lại với độ chính xác rất cao.

---

## Nguồn (1)
- [[2026-12-18_radar_Single-Hydrophone_Multi-Vessel|Single-Hydrophone Multi-Vessel TDOA Estimation Using AIS-Derived Information under Lloyd's-Mirror Interference]] · [link](https://arxiv.org/abs/2612.26188) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
