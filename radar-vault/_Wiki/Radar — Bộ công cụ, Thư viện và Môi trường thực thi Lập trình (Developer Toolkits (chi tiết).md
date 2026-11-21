---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-07'
---

# Bộ công cụ, Thư viện và Môi trường thực thi Lập trình (Developer Toolkits — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ công cụ, Thư viện và Môi trường thực thi Lập trình (Developer Toolkits]] · 10 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **Next.js & Expo**: Next.js tích hợp các tính năng React mới nhất cùng công cụ JavaScript dựa trên Rust để tăng tốc độ build. Expo là nền tảng nguồn mở cho phép tạo ứng dụng native chạy trên Android, iOS và Web bằng React và JavaScript, tích hợp sâu với các dịch vụ lưu trữ EAS (Expo Application Services).
- **Nub**: Bộ công cụ tất cả trong một viết bằng Rust giúp tăng cường sức mạnh cho Node.js gốc (stock Node.js) mà không thay thế nó. Nub hỗ trợ chạy trực tiếp TypeScript/JSX không cần build, chạy script nhanh hơn 24 lần so với pnpm run, tạo shim quản lý gói và tích hợp trình quản lý phiên bản Node.js.
- **pnpm**: Trình quản lý gói Node.js hiệu quả, liên kết các tệp trong `node_modules` từ một kho lưu trữ duy nhất trên đĩa để tránh sao chép trùng lặp. Dự án đang thử nghiệm cổng CLI viết bằng Rust có tên là `pacquet`.
- **Tree-sitter**: Thư viện phân tích cú pháp tăng dần viết bằng C, có khả năng xây dựng cây cú pháp cụ thể cho tệp nguồn và cập nhật hiệu quả khi tệp bị chỉnh sửa, hoạt động tốt ngay cả khi có lỗi cú pháp.
- **Zola**: Trình tạo trang tĩnh (SSG) bằng Rust sử dụng công cụ mẫu Tera (thay thế cho Hugo và Go template). Zola tích hợp sẳn các tính năng như biên dịch Sass, xử lý hình ảnh, kiểm tra liên kết ngoài và tìm kiếm không cần máy chủ.
- **Thư viện lõi**: Guava (Google) cung cấp các kiểu tập hợp mới, bộ sưu tập bất biến và tiện ích đồng thời cho Java. Tokio cung cấp nền tảng I/O không chặn, hướng sự kiện cho Rust. Hyper đóng vai trò là thư viện HTTP cấp thấp, hiệu năng cao làm nền tảng cho các khung như Axum hoặc Warp.

## Nguồn (10)
- [[2026-08-07_radar_microsoftvscode|microsoft/vscode]] · [link](https://github.com/microsoft/vscode)
- [[2026-08-07_radar_expoexpo|expo/expo]] · [link](https://github.com/expo/expo)
- [[2026-08-07_radar_tree-sittertree-sitter|tree-sitter/tree-sitter]] · [link](https://github.com/tree-sitter/tree-sitter)
- [[2026-08-07_radar_nubjsnub|nubjs/nub]] · [link](https://github.com/nubjs/nub)
- [[2026-08-07_radar_getzolazola|getzola/zola]] · [link](https://github.com/getzola/zola)
- [[2026-08-07_radar_googleguava|google/guava]] · [link](https://github.com/google/guava)
- [[2026-08-06_radar_vercelnextjs|vercel/next.js]] · [link](https://github.com/vercel/next.js)
- [[2026-08-06_radar_pnpmpnpm|pnpm/pnpm]] · [link](https://github.com/pnpm/pnpm)
- [[2026-08-06_radar_tokio-rstokio|tokio-rs/tokio]] · [link](https://github.com/tokio-rs/tokio)
- [[2026-08-06_radar_hyperiumhyper|hyperium/hyper]] · [link](https://github.com/hyperium/hyper)

## Liên quan
- [[Radar — Thư viện Lập trình, Giao diện và Công cụ Phát triển (Frontend & DevTools)]]
- [[Radar — Hạ tầng Web, CMS và Thư viện Giao diện Hiện đại (Modern Web Infrastructure, CMS]]
- [[Radar — Phát triển Web, Giao diện và CMS Mã nguồn mở]]