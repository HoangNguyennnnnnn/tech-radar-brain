---
type: note
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-03'
---

# Hạ Tầng Bảo Mật, Xác Thực Auth & CMS Mã Nguồn Mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ Tầng Bảo Mật, Xác Thực Auth & CMS Mã Nguồn Mở]] · 6 nguồn · 🗓 2026-10-25

## Tổng hợp đầy đủ

Cập nhật hạ tầng web và bảo mật máy chủ:
- **[[Radar — Hạ Tầng Bảo Mật, Xác Thực Auth & CMS Mã Nguồn Mở|Logto]] (Bài 2):** Hạ tầng mã nguồn mở hỗ trợ OIDC, OAuth 2.1, RBAC, Multi-tenancy dành cho các ứng dụng SaaS và AI platforms, giúp tích hợp luồng đăng nhập nhanh chóng.
- **EmDash (Bài 14):** CMS mã nguồn mở viết bằng TypeScript trên nền Astro, chạy trên Cloudflare (D1, R2, Workers). Giải quyết bài toán bảo mật của WordPress bằng cách cô lập plugin trong các Worker sandbox.
- **LiteBox (Bài 54):** Hệ điều hành thư viện (Library OS) chú trọng bảo mật do Microsoft phát triển, cắt giảm giao diện tiếp xúc với máy chủ hosting để cách ly ứng dụng Linux trên Windows hoặc môi trường SEV-SNP.
- **LibreChat v0.8.8 (Bài 27):** Bản sao ChatGPT mở rộng thêm API quản lý Agent, môi trường làm việc code gắn kèm (attached code workers) và bộ điều khiển phê duyệt lệnh/file.
- **Mailu (Bài 6) & PHP (Bài 9):** Mailu cập nhật hệ thống máy chủ email Docker đầy đủ tính năng (IMAP, SMTP, DMARC, Antispam); PHP tiếp tục duy trì mã nguồn mở cốt lõi cho trình thông dịch.

---

## Nguồn (6)
- [[2026-10-25_radar_logto-iologto|logto-io/logto]] · [link](https://github.com/logto-io/logto)
- [[2026-10-25_radar_MailuMailu|Mailu/Mailu]] · [link](https://github.com/Mailu/Mailu)
- [[2026-10-24_radar_phpphp-src|php/php-src]] · [link](https://github.com/php/php-src)
- [[2026-10-22_radar_emdash-cmsemdash|emdash-cms/emdash]] · [link](https://github.com/emdash-cms/emdash)
- [[2026-10-20_radar_LibreChat-AILibreChat|LibreChat-AI/LibreChat]] · [link](https://github.com/LibreChat-AI/LibreChat)
- [[2026-10-14_radar_microsoftlitebox|microsoft/litebox]] · [link](https://github.com/microsoft/litebox)

## Liên quan
- [[Radar — Hạ tầng Mã nguồn mở, Công cụ Web, Mạng và Xác thực]]