---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-29
---

# Giải pháp giám sát điểm cuối MiniSentinel EDR — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

[[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR|MiniSentinel EDR]] v1.0.0 (tài khoản kathaleenprahm) là công cụ an ninh mạng dạng tác tử (agent) giúp phát hiện và phản ứng sự cố trên điểm cuối Windows. Phần mềm sử dụng dữ liệu WMI/CIM native của Windows để theo dõi quá trình khởi tạo tiến trình và tham số dòng lệnh theo chu kỳ 1.5 giây. 

Hệ thống tập trung phát hiện các kỹ thuật tấn công phổ biến gồm: tập lệnh PowerShell bị xáo trộn hoặc mã hóa Base64, các công cụ hệ thống bị lợi dụng (LOLBins như `mshta.exe` hoặc `certutil -urlcache`), cùng các hành động chuẩn bị mã hóa của [[Ransomware]] như gọi lệnh `vssadmin delete shadows`. Khi kích hoạt cờ `--kill`, phần mềm sẽ chuyển sang chế độ Active Containment và ngay lập tức chấm dứt tiến trình vi phạm khi phát hiện hành vi nguy hiểm.

---

## Nguồn (1)
- [[2026-12-29_radar_kathaleenprahmSentinel-edr-lit|kathaleenprahm/Sentinel-edr-lite]] · [link](https://github.com/kathaleenprahm/Sentinel-edr-lite) · 📅 2026-12-28T16:19:21Z