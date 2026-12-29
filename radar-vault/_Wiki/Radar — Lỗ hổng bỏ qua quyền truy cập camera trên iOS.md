---
type: note
aliases:
- iOS
- Camera Permission
- Audit Token
- Fig Capture Source
- Apple Measure
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-29'
---

# Lỗ hổng bỏ qua quyền truy cập camera trên iOS

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Vấn đề

- Ứng dụng độc hại bị người dùng từ chối cấp quyền camera vẫn có thể âm thầm nhận luồng video trực tiếp từ camera. · 🗓 2026-12-17
- Tiến trình quản lý camera (camera daemon) của iOS không xác minh tính sở hữu của ứng dụng yêu cầu đối với token nguồn camera (sourceToken). · 🗓 2026-12-17

## Điểm chính

- Một thử nghiệm PoC cho thấy ứng dụng sandbox iOS lấy được luồng camera live dù bị người dùng từ chối quyền ("Don't Allow").
- Ứng dụng khai thác bằng cách lấy token camera do ứng dụng Measure của Apple khởi tạo.
- Daemon camera (Fig Capture Source) lưu trữ permission của Measure và cung cấp dữ liệu cho ứng dụng PoC mà không kiểm tra quyền sở hữu.
- Lỗ hổng không yêu cầu entitlement đặc biệt và vượt qua rào cản sandbox của [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|iOS]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng bỏ qua quyền truy cập camera trên iOS (chi tiết)|Lỗ hổng bỏ qua quyền truy cập camera trên iOS — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_Tapping_Dont_Allow_did_not_sto|Tapping Don't Allow did not stop an app from accessing camera in iOS]] · [link](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · 📅 Wed, 16 Dec 2026 19:19:40 +0000

## Liên quan
- [[Radar — Dự án phát triển Cyanide và Terminus cho hệ điều hành iOS]]