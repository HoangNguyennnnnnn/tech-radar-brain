---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Predator Spyware
- Kryptos Logic
- Home Assistant
- orjson
- MediaTek mt_wifi
- WPA3 Bypass
updated: '2026-12-15'
status: draft
source_count: 3
---

# Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-15

## Vấn đề

- Công ty an ninh mạng Kryptos Logic cung cấp mã nguồn tiếp sức cho phần mềm gián điệp Predator, gây ra hàng loạt vụ tấn công mạng toàn cầu. · 🗓 2026-12-15
- Lỗ hổng nghiêm trọng trong thư viện `orjson` buộc Home Assistant phải ngắt kết nối truy cập từ xa của hàng triệu người dùng cho đến khi cập nhật phiên bản 2026.12.2. · 🗓 2026-12-15
- Driver Wi-Fi độc quyền `mt_wifi` của MediaTek chứa lỗ hổng nghiêm trọng cho phép bỏ qua xác thực WPA2/WPA3 và gây từ chối dịch vụ (DoS) qua sóng vô tuyến. · 🗓 2026-12-15

## Điểm chính

- Công ty Kryptos Logic (Mỹ) bị phanh phui việc cung cấp mã khai thác cho mạng lưới phần mềm gián điệp Intellexa Predator.
- Home Assistant phát hành khẩn cấp bản sửa lỗi 2026.12.2 khắc phục lỗ hổng xử lý JSON trong thư viện `orjson`.
- Công bố chuỗi lỗ hổng nghiêm trọng trên driver router MediaTek `mt_wifi`, khuyến nghị người dùng chuyển sang OpenWrt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng (chi tiết)|Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng — chi tiết]]

## Nguồn (3)
- [[2026-12-15_radar_US_cybersecurity_firm_Kryptos_|US cybersecurity firm Kryptos Logic provided code which powered Predator spyware]] · [link](https://www.lighthousereports.com/investigation/hidden-exploits/) · 📅 Mon, 14 Dec 2026 17:30:31 +0000
- [[2026-12-13_radar_Critical_security_update_in_Ho|Critical security update in Home Assistant 2026.12.2]] · [link](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · 📅 Sat, 12 Dec 2026 17:04:55 +0000
- [[2026-12-13_radar_MediaTek_AP_driver_WPA2WPA3_au|MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more]] · [link](https://www.openwall.com/lists/oss-security/2026/12/12/5) · 📅 Sat, 12 Dec 2026 17:42:47 +0000

## Liên quan
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]]