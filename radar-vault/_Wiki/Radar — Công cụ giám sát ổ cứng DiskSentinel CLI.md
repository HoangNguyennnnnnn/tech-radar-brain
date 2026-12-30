---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- DiskSentinel CLI
- S.M.A.R.T
- NVMe
- SSD
- Windows
updated: '2026-12-30'
status: draft
source_count: 1
---

# Công cụ giám sát ổ cứng DiskSentinel CLI

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- DiskSentinel CLI là tiện ích dòng lệnh giám sát sức khỏe ổ cứng HDD và SSD trên hệ điều hành Windows.
- Truy vấn dữ liệu S.M.A.R.T và Storage Reliability Counters qua API Windows Storage Management.
- Theo dõi mức độ hao mòn SSD, nhiệt độ hoạt động và lỗi đọc chưa khắc phục (uncorrected read errors).
- Phát cảnh báo khi nhiệt độ vượt quá 55°C hoặc tuổi thọ còn lại của SSD dưới 15%.
- Viết thuần bằng thư viện chuẩn Python, không cần cài đặt thêm thư viện phụ thuộc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI (chi tiết)|Công cụ giám sát ổ cứng DiskSentinel CLI — chi tiết]]

## Nguồn (1)
- [[2026-12-29_radar_kathaleenprahmDisk-sentinel-cl|kathaleenprahm/Disk-sentinel-cli]] · [link](https://github.com/kathaleenprahm/Disk-sentinel-cli) · 📅 2026-12-28T16:03:49Z

## Liên quan
- [[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard]]
- [[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR]]