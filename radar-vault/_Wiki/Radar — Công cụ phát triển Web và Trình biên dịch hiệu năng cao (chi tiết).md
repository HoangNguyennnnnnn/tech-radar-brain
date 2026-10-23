---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-23
---

# Công cụ phát triển Web và Trình biên dịch hiệu năng cao — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ phát triển Web và Trình biên dịch hiệu năng cao]] · 4 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Hệ sinh thái [[Radar — Công cụ phát triển Web hiệu năng cao dựa trên Rust|VoidZero]] và công cụ Rust**:
  - `Oxc` (50) là tập hợp các công cụ hiệu năng cao cho JavaScript và TypeScript viết bằng Rust. Oxc đóng vai trò là parser và resolver nền tảng cho Rolldown, đồng thời cung cấp công cụ kiểm tra lỗi nhanh (oxlint) và định dạng mã (oxfmt).
  - `Rolldown` (52) là trình đóng gói mã nguồn JS/TS viết bằng Rust, thuộc sở hữu của [[Radar — Công cụ phát triển Web hiệu năng cao dựa trên Rust|VoidZero]] Inc. Rolldown hướng tới việc cung cấp API tương thích với Rollup nhưng có tốc độ và phạm vi hoạt động tương tự esbuild, đóng vai trò là nhân tố cốt lõi trong tương lai của Vite.
  - `Vite` (22) là công cụ phát triển frontend thế hệ mới nổi bật với khả năng khởi động máy chủ tức thì và cập nhật nóng (HMR) cực nhanh. Vite đang tích hợp Rolldown để tối ưu hóa quá trình build sản phẩm đầu ra.
- **Quản lý trạng thái bất đồng bộ**:
  - `TanStack Query` (1) (trước đây là React Query) cung cấp giải pháp quản lý trạng thái bất đồng bộ, hỗ trợ caching, tự động tải lại dữ liệu (refetching), phân trang, infinite scroll và đồng bộ hóa trạng thái máy chủ cho React, Solid, Svelte và Vue.

## Nguồn (4)
- [[2026-08-23_radar_TanStackquery|TanStack/query]] · [link](https://github.com/TanStack/query)
- [[2026-08-22_radar_vitejsvite|vitejs/vite]] · [link](https://github.com/vitejs/vite)
- [[2026-08-21_radar_oxc-projectoxc|oxc-project/oxc]] · [link](https://github.com/oxc-project/oxc)
- [[2026-08-21_radar_rolldownrolldown|rolldown/rolldown]] · [link](https://github.com/rolldown/rolldown)