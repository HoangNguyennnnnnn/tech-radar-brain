---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Redis
- Data Breach
- Backup Leak
- Security Incident
- AWS KMS
updated: '2026-12-17'
status: draft
source_count: 1
---

# Sự cố rò rỉ dữ liệu sao lưu tại Redis

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-17

## Vấn đề

- Hệ thống môi trường phát triển của Redis bị xâm nhập trái phép khiến 8,4 MB dữ liệu sao lưu từ 26 cơ sở dữ liệu khách hàng bị rò rỉ. · 🗓 2026-12-17
- Khóa ký các gói phần mềm nguồn mở Redis (Open Source package signing key) bị ảnh hưởng, buộc công ty phải thu hồi và phát hành lại toàn bộ khóa ký cho các kho APT và RPM. · 🗓 2026-12-17

## Điểm chính

- Redis xác nhận sự cố an ninh mạng ảnh hưởng đến hệ thống phát triển và các bản phát hành phần mềm.
- Hacker đã lấy đi 8,4 MB tệp sao lưu thuộc về 26 cơ sở dữ liệu khách hàng.
- Không có thư viện Redis client chính thức nào bị can thiệp mã độc.
- Redis đã thay thế toàn bộ khóa ký Open Source cho các kho lưu trữ gói APT (Debian/Ubuntu) và RPM (Rocky Linux/AlmaLinux).
- Chuyển quy trình tạo chữ ký số sang AWS Key Management Service (AWS KMS) để cách ly khóa tư nhân khỏi GitHub Actions.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis (chi tiết)|Sự cố rò rỉ dữ liệu sao lưu tại Redis — chi tiết]]

## Nguồn (1)
- [[2026-12-17_radar_Redis_confirms_breach_84_MB_of|Redis confirms breach: 8.4 MB of backups from 26 customer databases taken]] · [link](https://redis.io/blog/security-incident-redis-development-systems-122026/) · 📅 Wed, 16 Dec 2026 18:45:47 +0000

## Liên quan
- [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản]]
- [[Radar — Sự cố Rò rỉ Dữ liệu của KDDI Nhật Bản (chi tiết)]]
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]]