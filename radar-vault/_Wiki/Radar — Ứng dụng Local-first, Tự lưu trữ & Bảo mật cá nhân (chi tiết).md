---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-19
---

# Ứng dụng Local-first, Tự lưu trữ & Bảo mật cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Local-first, Tự lưu trữ & Bảo mật cá nhân]] · 12 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **Tài chính cá nhân bảo mật**: Actual Budget là công cụ quản lý ngân sách theo phương pháp phong bì (envelope budgeting) miễn phí, chạy local-first bằng NodeJS và đồng bộ mượt mà giữa các thiết bị. Wealthfolio tập trung vào theo dõi danh mục đầu tư, tài sản ròng và mô phỏng tài chính, lưu trữ dữ liệu cục bộ và hỗ trợ đồng bộ hóa tùy chọn qua Wealthfolio Connect.
- **Công cụ chuyên dụng chạy trên trình duyệt**: Stirling-PDF cung cấp hơn 50 công cụ chỉnh sửa, ký, chuyển đổi PDF chạy trực tiếp trên desktop, trình duyệt hoặc máy chủ riêng qua API. GeoLibre là nền tảng GIS cloud-native gọn nhẹ chạy trên Tauri v2, tích hợp hơn 1.000 công cụ xử lý địa lý chạy hoàn toàn bằng WebAssembly trong trình duyệt.
- **Hồi sinh phần cứng bằng AI cục bộ**: EchoMuse thay thế firmware Alexa trên Echo Dot thế hệ 2 bằng máy chủ Go và Python, biến thiết bị thành vệ tinh thoại ESPHome chạy hoàn toàn local kết nối với Home Assistant. Fugleramme biến Raspberry Pi và màn hình e-ink thành khung tranh nhận diện tiếng chim hót thời gian thực bằng AI cục bộ (dựa trên BirdNET-Go) và hiển thị dưới dạng minh họa phong cách thế kỷ 18.
- **Hạ tầng & Tiện ích tự lưu trữ**: celld (từ Deno) cho phép tự chạy các ứng dụng Cloudflare Workers (Durable Objects, D1, R2) trên máy riêng sử dụng SQLite và lưu trữ S3 mà không cần control plane phức tạp. Supabase cung cấp nền tảng phát triển [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]] mã nguồn mở thay thế [[Radar — Khung phát triển ứng dụng AI và Tự động hóa quy trình|Firebase]]. Hyperswitch là hạ tầng thanh toán mã nguồn mở giúp tối ưu chi phí và định tuyến thông minh. BrewUI mang đến giao diện macOS GUI chính thức cho Homebrew viết bằng SwiftUI. SparkyFitness là giải pháp tự lưu trữ theo dõi sức khỏe gia đình thay thế MyFitnessPal. Immich cung cấp hệ thống quản lý ảnh/video hiệu năng cao hỗ trợ sao lưu tự động và tìm kiếm bằng CLIP. LocalSend cho phép chia sẻ file an toàn giữa các thiết bị trong mạng nội bộ qua giao thức HTTPS mà không cần kết nối Internet. Tinycast là trình khởi chạy (launcher) siêu nhẹ dưới 100MB RAM cho macOS hỗ trợ các extension Raycast.

## Nguồn (12)
- [[2026-09-19_radar_actualbudgetactual|actualbudget/actual]] · [link](https://github.com/actualbudget/actual)
- [[2026-09-19_radar_Stirling-ToolsStirling-PDF|Stirling-Tools/Stirling-PDF]] · [link](https://github.com/Stirling-Tools/Stirling-PDF)
- [[2026-09-19_radar_denolandcelld|denoland/celld]] · [link](https://github.com/denoland/celld)
- [[2026-09-19_radar_wilbowesEchoMuse|wilbowes/EchoMuse]] · [link](https://github.com/wilbowes/EchoMuse)
- [[2026-09-19_radar_arnegiacomofugleramme|arnegiacomo/fugleramme]] · [link](https://github.com/arnegiacomo/fugleramme)
- [[2026-09-18_radar_abue-ammartinycast|abue-ammar/tinycast]] · [link](https://github.com/abue-ammar/tinycast)
- [[2026-09-17_radar_wealthfoliowealthfolio|wealthfolio/wealthfolio]] · [link](https://github.com/wealthfolio/wealthfolio)
- [[2026-09-17_radar_opengeosGeoLibre|opengeos/GeoLibre]] · [link](https://github.com/opengeos/GeoLibre)
- [[2026-09-17_radar_HomebrewBrewUI|Homebrew/BrewUI]] · [link](https://github.com/Homebrew/BrewUI)
- [[2026-09-17_radar_CodeWithCJSparkyFitness|CodeWithCJ/SparkyFitness]] · [link](https://github.com/CodeWithCJ/SparkyFitness)
- [[2026-09-16_radar_immich-appimmich|immich-app/immich]] · [link](https://github.com/immich-app/immich)
- [[2026-09-16_radar_localsendlocalsend|localsend/localsend]] · [link](https://github.com/localsend/localsend)