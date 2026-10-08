---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-08'
status: draft
source_count: 11
---

# Trình biên dịch, Khung phát triển & Công cụ lập trình (Compilers, Frameworks & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình biên dịch, Khung phát triển & Công cụ lập trình (Compilers, Frameworks &]] · 11 nguồn · 🗓 2026-10-05

## Tổng hợp đầy đủ

- **scriptc**: Trình biên dịch TypeScript-to-Native của Vercel Labs. Biên dịch TS/JS sang IR định kiểu, mã nguồn C, LLVM IR, mã máy và WebAssembly. Các bản build tĩnh đi kèm một runtime native nhỏ gọn, không chứa Node hay JS engine.
- **Roundhouse**: Dự án biên dịch ứng dụng Rails (Ruby) thành các ngôn ngữ đích khác (Rust, Swift, TypeScript, Go, Elixir, Kotlin, C#). Roundhouse khôi phục thông tin kiểu dữ liệu của Rails thông qua suy luận toàn chương trình (whole-program inference) mà không cần chú thích kiểu (type annotations) hay khởi chạy cơ sở dữ liệu.
- **vinext**: Plugin Vite do Cloudflare phát triển nhằm tái triển khai bề mặt API của Next.js (hỗ trợ cả App Router và Pages Router, React Server Components, Server Actions, middleware, v.v.) để triển khai trực tiếp trên Cloudflare Workers hoặc Node.js.
- **Iced**: Thư viện GUI đa nền tảng cho Rust lấy cảm hứng từ kiến trúc Elm (State, Messages, View, Update), hỗ trợ Windows, macOS, Linux và Web với các bộ render wgpu và tiny-skia.
- **Toasty**: ORM bất đồng bộ (async ORM) cho Rust hỗ trợ SQLite/Turso, PostgreSQL, MySQL và DynamoDB. Toasty không ẩn đi các tính năng của cơ sở dữ liệu mà tối ưu hóa dựa trên cơ sở dữ liệu đích để tránh các truy vấn kém hiệu quả.
- **Reth (Rust Ethereum)**: Bản triển khai lớp thực thi (execution layer) của giao thức Ethereum bằng Rust, tập trung vào tính mô-đun, hiệu năng cao và thân thiện với người đóng góp.
- **Firebase Apple SDK**: SDK dành cho phát triển ứng dụng Apple của Firebase. Thông báo quan trọng: Các phiên bản mới sẽ không còn được xuất bản lên CocoaPods sau tháng 10/2026. Đồng thời ra mắt bản thử nghiệm (preview) của bộ chuyển đổi khung Gemini Foundation Models (Firebase AI Logic).
- **fearless_simd**: Thư viện Rust giúp sử dụng SIMD an toàn hơn thông qua các hàm nội tại (intrinsics) và trừu tượng hóa an toàn, chứa rất ít mã nguồn không an sau (unsafe code).
- **sqlfluff**: Công cụ linter và tự động định dạng (auto-formatter) SQL mô-đun, hỗ trợ nhiều phương ngữ (dialects) và mã mẫu (Jinja, dbt).
- **TensorFlow**: Nền tảng học máy mã nguồn mở của Google. Cung cấp các API ổn định cho Python và C++, hỗ trợ tăng tốc GPU thông qua các Device Plugins cho DirectX và macOS-metal.
- **GitHub Actions Runner Images**: Kho lưu trữ chứa mã nguồn cấu hình các hình ảnh máy ảo (VM images) cho các runner do GitHub lưu trữ và các agent của Azure Pipelines (hỗ trợ Ubuntu 26.04, macOS 15/26, Windows Server 2025).

## Nguồn (11)
- [[2026-10-05_radar_sqlfluffsqlfluff|sqlfluff/sqlfluff]] · [link](https://github.com/sqlfluff/sqlfluff)
- [[2026-10-02_radar_rubysroundhouse|rubys/roundhouse]] · [link](https://github.com/rubys/roundhouse)
- [[2026-10-02_radar_iced-rsiced|iced-rs/iced]] · [link](https://github.com/iced-rs/iced)
- [[2026-10-02_radar_firebasefirebase-ios-sdk|firebase/firebase-ios-sdk]] · [link](https://github.com/firebase/firebase-ios-sdk)
- [[2026-10-01_radar_cloudflarevinext|cloudflare/vinext]] · [link](https://github.com/cloudflare/vinext)
- [[2026-09-28_radar_linebenderfearless_simd|linebender/fearless_simd]] · [link](https://github.com/linebender/fearless_simd)
- [[2026-09-28_radar_tokio-rstoasty|tokio-rs/toasty]] · [link](https://github.com/tokio-rs/toasty)
- [[2026-09-28_radar_paradigmxyzreth|paradigmxyz/reth]] · [link](https://github.com/paradigmxyz/reth)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-28_radar_vercel-labsscriptc|vercel-labs/scriptc]] · [link](https://github.com/vercel-labs/scriptc)
- [[2026-09-28_radar_actionsrunner-images|actions/runner-images]] · [link](https://github.com/actions/runner-images)

## Liên quan
- [[Radar — Phát triển Web & Trình biên dịch Thế hệ mới]]