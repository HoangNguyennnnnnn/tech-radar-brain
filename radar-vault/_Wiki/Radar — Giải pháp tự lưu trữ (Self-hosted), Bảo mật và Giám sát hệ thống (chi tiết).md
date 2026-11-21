---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-18'
---

# Giải pháp tự lưu trữ (Self-hosted), Bảo mật và Giám sát hệ thống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp tự lưu trữ (Self-hosted), Bảo mật và Giám sát hệ thống]] · 6 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Bảo mật và Ảo hóa**:
  - `Vaultwarden` (10) (trước đây là bitwarden_rs) là bản triển khai máy chủ không chính thức tương thích với API của Bitwarden Client, viết bằng Rust. Nó hỗ trợ đầy đủ các tính năng như Personal Vault, chia sẻ mật khẩu trong tổ chức, xác thực 2 yếu tố (FIDO2, YubiKey) và yêu cầu chạy qua HTTPS.
  - `Firecracker` (58) là công nghệ ảo hóa mã nguồn mở được phát triển bởi Amazon Web Services (AWS) để chạy các dịch vụ như AWS Lambda và AWS Fargate. Firecracker sử dụng KVM của Linux để tạo ra các microVM gọn nhẹ, loại bỏ các thiết bị không cần thiết để giảm thiểu diện tích tấn công bảo mật và tăng tốc độ khởi động.
  - `PayloadsAllTheThings` (13) là danh sách tổng hợp các payload hữu ích và kỹ thuật vượt qua (bypass) các cơ chế bảo mật phục vụ cho kiểm thử xâm nhập (Pentest) và giải các thử thách CTF.
- **Giám sát và Xuất bản tự lưu trữ**:
  - `Neko Master` (57) là bảng điều khiển hiện đại giúp trực quan hóa và phân tích lưu lượng mạng trong môi trường gateway cục bộ theo thời gian thực qua WebSocket, hỗ trợ lưu trữ dữ liệu tùy chọn vào ClickHouse.
  - `tickflow-stock-panel` (18) là bàn làm việc định lượng tự lưu trữ, không cần vận hành cho thị trường chứng khoán A-share (Trung Quốc), tích hợp Polars để quét mã cổ phiếu và LLM để phân tích kỹ thuật/cơ bản.
  - `Ghost` (51) là nền tảng xuất bản nội dung, quản lý thành viên và bản tin độc lập, hỗ trợ cài đặt cục bộ qua `ghost-cli` hoặc sử dụng dịch vụ quản lý Ghost(Pro).

## Nguồn (6)
- [[2026-08-23_radar_dani-garciavaultwarden|dani-garcia/vaultwarden]] · [link](https://github.com/dani-garcia/vaultwarden)
- [[2026-08-23_radar_swisskyrepoPayloadsAllTheThing|swisskyrepo/PayloadsAllTheThings]] · [link](https://github.com/swisskyrepo/PayloadsAllTheThings)
- [[2026-08-23_radar_shy3130tickflow-stock-panel|shy3130/tickflow-stock-panel]] · [link](https://github.com/shy3130/tickflow-stock-panel)
- [[2026-08-22_radar_TryGhostGhost|TryGhost/Ghost]] · [link](https://github.com/TryGhost/Ghost)
- [[2026-08-21_radar_foru17neko-master|foru17/neko-master]] · [link](https://github.com/foru17/neko-master)
- [[2026-08-21_radar_firecracker-microvmfirecracker|firecracker-microvm/firecracker]] · [link](https://github.com/firecracker-microvm/firecracker)

## Liên quan
- [[Radar — Giải pháp phần mềm tự lưu trữ (Self-hosted) bảo mật quyền riêng tư]]