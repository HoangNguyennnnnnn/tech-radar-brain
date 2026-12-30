---
type: note
aliases:
- MiniSentinel EDR
- Cybersecurity
- Windows
- MITRE ATT&CK
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-30'
---

# Giải pháp giám sát điểm cuối MiniSentinel EDR

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- MiniSentinel EDR là tác tử giám sát hành vi điểm cuối (EDR) nhẹ và mã nguồn mở cho hệ điều hành Windows.
- Giám sát tiến trình và dòng lệnh theo thời gian thực để phát hiện các mối đe dọa theo chuẩn [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|MITRE ATT&CK]].
- Nhận diện các tập lệnh mã hóa PowerShell (`-enc`, `-w hidden`), công cụ LOLBins (`mshta.exe`, `certutil`) và hành vi xóa shadow copy của mã độc mã hóa dữ liệu.
- Tích hợp chế độ chủ động ngăn chặn (`--kill`) để tự động dừng các tiến trình độc hại.
- Viết hoàn toàn bằng thư viện chuẩn Python kết hợp với WMI/CIM của Windows.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giải pháp giám sát điểm cuối MiniSentinel EDR (chi tiết)|Giải pháp giám sát điểm cuối MiniSentinel EDR — chi tiết]]

## Nguồn (1)
- [[2026-12-29_radar_kathaleenprahmSentinel-edr-lit|kathaleenprahm/Sentinel-edr-lite]] · [link](https://github.com/kathaleenprahm/Sentinel-edr-lite) · 📅 2026-12-28T16:19:21Z

## Liên quan
- [[Radar — Bộ công cụ bảo mật hệ thống Windows PrivEscAuditor và ClipboardCryptoGuard]]
- [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI]]
- [[Radar — Công cụ giám sát ổ cứng DiskSentinel CLI (chi tiết)]]