---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-15
---

# Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng]] · 3 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Một chuỗi các sự cố an toàn thông tin nghiêm trọng vừa được công bố:
- **[[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|Mã độc]] Predator**: Công ty an toàn thông tin [[Radar — Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng|Kryptos Logic]] (Mỹ) bị phát hiện đã cung cấp các đoạn mã khai thác phục vụ cho phần mềm gián điệp Predator của Intellexa, tiếp tay cho các chiến dịch tấn công mạng quy mô lớn nhắm vào nhiều hạ tầng toàn cầu.
- **Lỗ hổng Home Assistant**: Nhà phát triển Home Assistant phải tung bản cập nhật khẩn cấp 2026.12.2 sau khi Trail of Bits phát hiện lỗ hổng nghiêm trọng trong thư viện xử lý `orjson`. Nabu Casa đã tạm thời ngắt kết nối dịch vụ đám mây Home Assistant Link đối với các phiên bản cũ để ngăn chặn nguy cơ bị khai thác từ xa.
- **[[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|Lỗ hổng]] Wi-Fi MediaTek**: Chuyên gia an ninh mạng phát hiện driver Wi-Fi độc quyền `mt_wifi` của MediaTek (dùng trên router ASUS, Xiaomi, TP-Link, GL.iNet) dính lỗi bỏ qua bước xác thực WPA2/WPA3 thông qua gói tin WPS vendor element và lỗi từ chối dịch vụ pre-auth DoS. Giải pháp khắc phục triệt để được đưa ra là chuyển sang dùng driver mã nguồn mở `mt76` trên OpenWrt.

---

## Nguồn (3)
- [[2026-12-15_radar_US_cybersecurity_firm_Kryptos_|US cybersecurity firm Kryptos Logic provided code which powered Predator spyware]] · [link](https://www.lighthousereports.com/investigation/hidden-exploits/) · 📅 Mon, 14 Dec 2026 17:30:31 +0000
- [[2026-12-13_radar_Critical_security_update_in_Ho|Critical security update in Home Assistant 2026.12.2]] · [link](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · 📅 Sat, 12 Dec 2026 17:04:55 +0000
- [[2026-12-13_radar_MediaTek_AP_driver_WPA2WPA3_au|MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more]] · [link](https://www.openwall.com/lists/oss-security/2026/12/12/5) · 📅 Sat, 12 Dec 2026 17:42:47 +0000