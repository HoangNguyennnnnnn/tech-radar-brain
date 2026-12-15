---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-28'
---

# Nền tảng và Công cụ Tự host (Self-hosted) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng và Công cụ Tự host (Self-hosted)]] · 11 nguồn · 🗓 2026-07-25

## Tổng hợp đầy đủ

Dưới đây là bản tổng hợp tin công nghệ đã được cập nhật, tích hợp đầy đủ thông tin cũ và mới:

Nhu cầu kiểm soát dữ liệu, [[Radar — Cập nhật Siri và Rủi ro Trì hoãn Tính năng Ghi âm trên Apple|quyền riêng tư]] và hạ tầng đang thúc đẩy sự phát triển của các nền tảng và [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|công cụ mã nguồn mở]], cho phép người dùng tự host ([[Radar — Nền tảng và Công cụ Tự host (Self-hosted)|self-hosted]]).

**Openship** (1) là một nền tảng triển khai tự host với CI/CD tích hợp. Nó cho phép người dùng đẩy code, triển khai container và quản lý hạ tầng từ một ứng dụng desktop, bảng điều khiển web hoặc CLI. Openship được thiết kế để dễ dàng cài đặt và sử dụng, với tùy chọn chạy control plane trên máy cục bộ hoặc CLI trên máy chủ. Ngoài ra, Openship cho phép người dùng solo quản lý máy chủ qua SSH bằng ứng dụng desktop (macOS, Windows, Linux) mà không cần để lộ control [[Radar — Phần mềm Quản trị Doanh nghiệp và Năng suất Nguồn mở (Open-source Enterprise &|plane]] ra ngoài Internet, hoặc dùng CLI cho môi trường đội ngũ.

**[[Radar — Nền tảng và Công cụ Tự host (Self-hosted)|ConvertX]]** (3) là một công cụ chuyển đổi tệp trực tuyến tự host, hỗ trợ hơn một nghìn định dạng khác nhau. Được viết bằng TypeScript, Bun và Elysia, nó có thể xử lý nhiều tệp cùng lúc, cung cấp bảo vệ bằng mật khẩu và hỗ trợ nhiều tài khoản. ConvertX có thể dễ dàng triển khai qua Docker và sử dụng các công cụ mã nguồn mở mạnh mẽ như FFmpeg, ImageMagick, Pandoc để chuyển đổi hàng loạt tệp tin bảo mật bằng mật khẩu.

**Instatic** (9) là một CMS trực quan hiện đại, tự host, được thiết kế để đơn giản hóa việc xây dựng và quản lý trang web. Toàn bộ hệ thống – trình chỉnh sửa trực quan, công cụ nội dung, quản lý phương tiện, xác thực, biểu mẫu, plugin và trình xuất bản – đều chạy trên một máy chủ Bun duy nhất, được hỗ trợ bởi SQLite hoặc Postgres. Instatic tạo ra HTML ngữ nghĩa thuần túy và CSS nhỏ gọn, không để lại mã máy móc của trình chỉnh sửa trên trang đã xuất bản. Đây là giải pháp CMS tự vận hành tối giản, loại bỏ sự phức tạp của các dịch vụ bên thứ ba.

**Jellyfin** (31) là một hệ thống truyền thông phần mềm miễn phí, mã nguồn mở, cho phép người dùng kiểm soát việc quản lý và stream nội dung đa phương tiện của họ. Đây là một giải pháp thay thế cho các hệ thống độc quyền như Emby và Plex, cung cấp khả năng hỗ trợ đa nền tảng đầy đủ nhờ được port sang nền tảng .NET. Jellyfin không có giấy phép hoặc tính năng cao cấp ẩn, hoàn toàn miễn phí và do cộng đồng phát triển.

**dbx** (17), một client cơ sở dữ liệu đa nền tảng với AI tích hợp, hỗ trợ tùy chọn tự host thông qua Docker, cho phép truy cập nhóm và phiên bản web cho môi trường chỉ trình duyệt. DBX nổi bật với kích thước cực nhẹ (20 MB), không yêu cầu Java hay Python, chạy được trên Desktop, Docker và Web, cho phép các AI agent truy vấn cơ sở dữ liệu trực tiếp qua [[Radar — Quản lý Cơ sở dữ liệu tích hợp AI và Giao thức MCP (AI-powered Databases &|MCP]].

**Buzz** biến không gian làm việc thành một Nostr relay, nơi mọi tin nhắn, phản hồi hay sự kiện git đều là các sự kiện được ký số, giúp con người và AI agent cùng hoạt động trong một phòng làm việc chung.

**LikeC4** cung cấp ngôn ngữ mô hình hóa [[Radar — Công cụ Phát triển Phần mềm và Ngôn ngữ|kiến trúc phần mềm]], tự động tạo ra các sơ đồ trực quan, cập nhật liên tục từ mã nguồn của dự án.

## Nguồn (11)
- [[2026-07-25_radar_oblienopenship|oblien/openship]] · [link](https://github.com/oblien/openship)
- [[2026-07-25_radar_C4illinConvertX|C4illin/ConvertX]] · [link](https://github.com/C4illin/ConvertX)
- [[2026-07-25_radar_CoreBunchInstatic|CoreBunch/Instatic]] · [link](https://github.com/CoreBunch/Instatic)
- [[2026-07-25_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-25_radar_likec4likec4|likec4/likec4]] · [link](https://github.com/likec4/likec4)
- [[2026-07-25_radar_blockbuzz|block/buzz]] · [link](https://github.com/block/buzz)
- [[2026-07-24_radar_t8y2dbx|t8y2/dbx]] · [link](https://github.com/t8y2/dbx)
- [[2026-07-24_radar_oblienopenship|oblien/openship]] · [link](https://github.com/oblien/openship)
- [[2026-07-24_radar_C4illinConvertX|C4illin/ConvertX]] · [link](https://github.com/C4illin/ConvertX)
- [[2026-07-24_radar_CoreBunchInstatic|CoreBunch/Instatic]] · [link](https://github.com/CoreBunch/Instatic)
- [[2026-07-24_radar_jellyfinjellyfin|jellyfin/jellyfin]] · [link](https://github.com/jellyfin/jellyfin)

## Liên quan
- [[Radar — Hạ tầng & Công cụ Self-hosting]]
- [[Radar — Giải pháp Tự lưu trữ và Quản lý Thiết bị Cá nhân]]
- [[Radar — Giải pháp tự lưu trữ (Self-hosted), Bảo mật và Giám sát hệ thống]]
- [[Radar — Tự động hóa UI dựa trên thị giác máy tính]]
- [[Radar — Quản lý nội dung & Tự động hóa truyền thông]]
- [[Radar — Mạng phi tập trung, Bảo mật và Vượt tường lửa]]
- [[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &]]