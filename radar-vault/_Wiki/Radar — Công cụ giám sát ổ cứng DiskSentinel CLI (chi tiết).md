---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-29'
---

# Công cụ giám sát ổ cứng DiskSentinel CLI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

[[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI|DiskSentinel CLI]] v1.0.0 (tài khoản kathaleenprahm) cung cấp giải pháp giám sát phần cứng lưu trữ dành cho các máy trạm Windows. Công cụ trực tiếp truy vấn giao diện Windows Storage Management APIs để thu thập chỉ số telemetry [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI|S.M.A.R.T]] từ các ổ cứng vật lý. Phần mềm hiển thị chi tiết nhiệt độ, tỷ lệ tuổi thọ còn lại của [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI|SSD]] [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI|NVMe]] và các lỗi đọc không sửa được nhằm đưa ra [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|cảnh báo sớm]] trước khi ổ cứng hỏng hoàn toàn. Hệ thống cho phép người dùng cấu hình ngưỡng nhiệt độ tối đa (mặc định 55°C) và tự động gắn nhãn cảnh báo đối với các SSD có mức độ tiêu hao linh kiện vượt ngưỡng an toàn (dưới 15% dung lượng ghi còn lại).

---

## Nguồn (1)
- [[2026-12-29_radar_kathaleenprahmDisk-sentinel-cl|kathaleenprahm/Disk-sentinel-cli]] · [link](https://github.com/kathaleenprahm/Disk-sentinel-cli) · 📅 2026-12-28T16:03:49Z

## Liên quan
- [[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR]]