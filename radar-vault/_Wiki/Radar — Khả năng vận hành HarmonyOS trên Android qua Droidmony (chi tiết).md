---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-29'
status: draft
source_count: 1
---

# Khả năng vận hành HarmonyOS trên Android qua Droidmony — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khả năng vận hành HarmonyOS trên Android qua Droidmony]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Dự án Droidmony (tài khoản NarYuki) ra mắt kho mã nguồn trên GitHub hỗ trợ thực thi hệ điều hành HarmonyOS ngay trên các thiết bị chạy Android kiến trúc arm64. Điểm đặc biệt của giải pháp này là vận hành HarmonyOS dưới dạng một ứng dụng thông thường mà không cần khởi tạo môi trường máy ảo (Virtual Machine) và không đòi hỏi thiết bị phải được mở khóa quyền truy cập gốc (Root). Cấu trúc mã nguồn của dự án được xây dựng bằng ngôn ngữ Kotlin kết hợp các mô-đun native, bao gồm các thư mục xử lý giao thức (protocol), môi trường thực thi (runtime), trình điều khiển (drivers) và lớp phủ (overlay). Dự án cũng tích hợp tài liệu hướng dẫn đa ngôn ngữ (Tiếng Anh, Tiếng Trung, Tiếng Nhật).

---

## Nguồn (1)
- [[2026-12-29_radar_NarYukiDroidmony|NarYuki/Droidmony]] · [link](https://github.com/NarYuki/Droidmony) · 📅 2026-12-28T08:05:24Z

## Liên quan
- [[Radar — Lớp tương thích ứng dụng Android Tinydroid]]