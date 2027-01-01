---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2027-01-01
---

# Bẫy Mạng Trapman Đối phó với AI Attack Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bẫy Mạng Trapman Đối phó với AI Attack Agent]] · 1 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

[[Radar — Bẫy Mạng Trapman Đối phó với AI Attack Agent|Trapman]] được thiết kế dưới dạng một mạng lưới honeynet định hình sẵn mô phỏng hạ tầng mạng của một công ty vận tải. Mỗi dịch vụ giả lập trong hệ thống sẽ rò rỉ một lượng nhỏ thông tin (địa chỉ, token quyền hạn thấp) để thu hút agent tấn công AI tiếp tục truy vấn. Do hệ thống không vận hành OS thực sự, nó làm cạn kiệt tài nguyên tính toán (token) của phía tấn công mà không gây nguy cơ cho hạ tầng thật.

---

## Nguồn (1)
- [[2027-01-01_radar_colombo-77Trapman|colombo-77/Trapman]] · [link](https://github.com/colombo-77/Trapman) · 📅 2026-12-28T20:59:58Z