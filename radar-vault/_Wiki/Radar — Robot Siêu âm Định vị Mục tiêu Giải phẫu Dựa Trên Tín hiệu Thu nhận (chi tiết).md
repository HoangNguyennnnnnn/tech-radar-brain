---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-21'
---

# Robot Siêu âm Định vị Mục tiêu Giải phẫu Dựa Trên Tín hiệu Thu nhận — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot Siêu âm Định vị Mục tiêu Giải phẫu Dựa Trên Tín hiệu Thu nhận]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Trong siêu âm y tế bằng robot, việc định vị các cấu trúc xương sâu như đốt sống thắt lưng bị giới hạn bởi số lần quét cho phép. Nếu di chuyển đầu dò đến các vị trí lặp lại thông tin, độ chính xác định vị sẽ không cải thiện. 
Nghiên cứu giới thiệu khung **SCOUT (Sequential Cross-modal Observation for Ultrasound Targeting)**. Hệ thống học một bộ đánh giá hình học để xếp hạng các hướng di chuyển đầu dò tiếp theo dựa trên lịch sử vị trí và độ thu nhận thông tin dự kiến. Bằng cách huấn luyện offline trên dữ liệu quét mật độ cao và áp dụng cơ chế "[[Radar — Robot Siêu âm Định vị Mục tiêu Giải phẫu Dựa Trên Tín hiệu Thu nhận|gain supervision]]" (thưởng cho các bước làm giảm sai số định vị), SCOUT cho phép robot tự động tìm ra đường quét tối ưu nhất để xác định cột sống bệnh nhân với số lần tiếp xúc ít nhất.

---

## Nguồn (1)
- [[2026-12-18_radar_SCOUT_Task-Driven_Robotic_Ultr|SCOUT: Task-Driven Robotic Ultrasound Scanning for Anatomical Target Localization]] · [link](https://arxiv.org/abs/2612.25719) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều khiển tự động robot siêu âm tim nội tâm mạc]]