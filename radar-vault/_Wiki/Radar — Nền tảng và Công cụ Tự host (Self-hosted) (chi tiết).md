---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-24
---

# Nền tảng và Công cụ Tự host (Self-hosted) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Công cụ Tự host (Self-hosted)]] · 5 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

Nhu cầu kiểm soát dữ liệu, quyền riêng tư và hạ tầng đang thúc đẩy sự phát triển của các nền tảng và [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|công cụ mã nguồn mở]], cho phép người dùng tự host ([[Radar — Nền tảng và Công cụ Tự host (Self-hosted)|self-hosted]]).

**Openship** (1) là một nền tảng triển khai tự host với CI/CD tích hợp. Nó cho phép người dùng đẩy code, triển khai container và quản lý hạ tầng từ một ứng dụng desktop, bảng điều khiển web hoặc CLI. Openship được thiết kế để dễ dàng cài đặt và sử dụng, với tùy chọn chạy control plane trên máy cục bộ hoặc CLI trên máy chủ.

**[[Radar — Nền tảng và Công cụ Tự host (Self-hosted)|ConvertX]]** (3) là một công cụ chuyển đổi tệp trực tuyến tự host, hỗ trợ hơn một nghìn định dạng khác nhau. Được viết bằng TypeScript, Bun và Elysia, nó có thể xử lý nhiều tệp cùng lúc, cung cấp bảo vệ bằng mật khẩu và hỗ trợ nhiều tài khoản. ConvertX có thể dễ dàng triển khai qua Docker.

**Instatic** (9) là một CMS trực quan hiện đại, tự host, được thiết kế để đơn giản hóa việc xây dựng và quản lý trang web. Toàn bộ hệ thống – trình chỉnh sửa trực quan, công cụ nội dung, quản lý phương tiện, xác thực, biểu mẫu, plugin và trình xuất bản – đều chạy trên một máy chủ Bun duy nhất, được hỗ trợ bởi SQLite hoặc Postgres. Instatic tạo ra HTML ngữ nghĩa thuần túy và CSS nhỏ gọn, không để lại mã máy móc của trình chỉnh sửa trên trang đã xuất bản.

**Jellyfin** (31) là một hệ thống truyền thông phần mềm miễn phí, mã nguồn mở, cho phép người dùng kiểm soát việc quản lý và stream nội dung đa phương tiện của họ. Đây là một giải pháp thay thế cho các hệ thống độc quyền như Emby và Plex, cung cấp khả năng hỗ trợ đa nền tảng đầy đủ nhờ được port sang nền tảng .NET. Jellyfin không có giấy phép hoặc tính năng cao cấp ẩn, hoàn toàn miễn phí và do cộng đồng phát triển.

Ngoài ra, **dbx** (17), một client cơ sở dữ liệu đa nền tảng với AI tích hợp, cũng hỗ trợ tùy chọn tự host thông qua Docker, cho phép truy cập nhóm và phiên bản web cho môi trường chỉ trình duyệt.

## Nguồn (5)
- [[2026-07-24_radar_oblienopenship|oblien/openship]] · [link](https://github.com/oblien/openship)
- [[2026-07-24_radar_C4illinConvertX|C4illin/ConvertX]] · [link](https://github.com/C4illin/ConvertX)
- [[2026-07-24_radar_CoreBunchInstatic|CoreBunch/Instatic]] · [link](https://github.com/CoreBunch/Instatic)
- [[2026-07-24_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-24_radar_jellyfinjellyfin|jellyfin/jellyfin]] · [link](https://github.com/jellyfin/jellyfin)