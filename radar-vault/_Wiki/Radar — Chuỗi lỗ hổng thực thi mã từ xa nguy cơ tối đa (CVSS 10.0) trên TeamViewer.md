---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- TeamViewer
- CVE-2026-125690
- RCE
- CVSS 10.0
- Remote Code Execution
- Vulnerability Chain
updated: '2026-12-18'
status: draft
source_count: 1
---

# Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-08

## Vấn đề

- Chuỗi lỗ hổng CVE-2026-125690 đạt điểm nghiêm trọng tuyệt đối (CVSS 10.0), cho phép kẻ tấn công thực thi mã từ xa (RCE) qua mạng trên máy tính cài đặt ứng dụng TeamViewer Client. · 🗓 2026-12-08
- Chi tiết kỹ thuật bị tạm ẩn khiến các quản trị viên chưa thể đánh giá chính xác cơ chế tấn công nếu chưa kịp nâng cấp phần mềm. · 🗓 2026-12-08

## Điểm chính

- TeamViewer phát hành cảnh báo an ninh TV-2026-1017 xác nhận một chuỗi lỗ hổng nguy cấp trên ứng dụng khách (Client) trên mọi nền tảng.
- Lỗ hổng nhận mã định danh CVE-2026-125690 với mức độ nghiêm trọng cao nhất CVSS 3.1: 10.0 (Critical).
- Chưa có ghi nhận về việc lỗ hổng bị khai thác thực tế ngoài không gian mạng trước thời điểm công bố.
- TeamViewer đã triển khai cơ chế bảo vệ từ phía máy chủ (server-side protection) để chặn các kết nối lạ từ những đối tác chưa từng kết nối trước đó tới thiết bị chưa cập nhật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer (chi tiết)|Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer — chi tiết]]

## Nguồn (1)
- [[2026-12-08_radar_Critical_Vulnerability_Chain_i|Critical Vulnerability Chain in TeamViewer Clients]] · [link](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) · 📅 Mon, 07 Dec 2026 11:35:17 +0000

## Liên quan
- [[Radar — Lỗ hổng thực thi lệnh từ xa nghiêm trọng CVE-2026-128988 trong PHP]]
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]]
- [[Radar — Lỗ hổng zero-day thực thi mã từ xa trên Zoom custom video codec]]