---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-17
---

# Sự cố rò rỉ dữ liệu sao lưu tại Redis — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Ngày 16/12/2026, [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]] phát hành thông cáo về sự cố an ninh nghiêm trọng xảy ra trên các hệ thống phát triển của hãng. Phía công ty xác nhận kẻ tấn công đã tiếp cận được các bản sao lưu môi trường dev, lấy đi 8,4 MB dữ liệu từ 26 cơ sở dữ liệu của khách hàng.

Mặc dù các thư viện kết nối client chính thức không bị cài mã độc, Redis đã thực hiện các biện pháp ứng phó khẩn cấp bao gồm: hủy bỏ khóa ký gói mã nguồn mở cũ và tạo các khóa ký riêng biệt cho kho APT và RPM. Người dùng cài đặt hoặc cập nhật Redis từ `packages.redis.io` được yêu cầu xóa khóa cũ và cấu hình khóa mới trước khi thực hiện thao tác tiếp theo. Để nâng cao an toàn, Redis chuyển toàn bộ hạ tầng sinh chữ ký số sang dịch vụ AWS KMS nhằm đảm bảo khóa tư nhân không bao giờ xuất hiện trực tiếp trong môi trường chạy GitHub Actions.

---

## Nguồn (1)
- [[2026-12-17_radar_Redis_confirms_breach_84_MB_of|Redis confirms breach: 8.4 MB of backups from 26 customer databases taken]] · [link](https://redis.io/blog/security-incident-redis-development-systems-122026/) · 📅 Wed, 16 Dec 2026 18:45:47 +0000