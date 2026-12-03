---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 7
---

# Tiện ích dòng lệnh & Quản lý kết nối (CLI & Network Utilities) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích dòng lệnh & Quản lý kết nối (CLI & Network Utilities)]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Tối ưu hóa quản trị máy chủ**: Submarine thay thế các công cụ truyền thống như PuTTY và WinSCP bằng một cửa sổ tab duy nhất hỗ trợ terminal, SFTP, chuyển tiếp cổng (SOCKS/HTTP), và quản lý Docker trực quan. Cấu hình người dùng được mã hóa bằng Argon2id + AES-256-GCM trước khi đồng bộ đám mây.
- **Tăng tốc tải dữ liệu và kiểm thử**: FluxDown hỗ trợ các giao thức HTTP/HTTPS, FTP, BitTorrent, eD2K, HLS và DASH với tính năng giới hạn băng thông bằng thuật toán token-bucket. Công cụ hey hỗ trợ tạo tải HTTP2, cho phép cấu hình số lượng yêu cầu, mức độ đồng thời và giới hạn tốc độ truy vấn (QPS) trực tiếp từ dòng lệnh.
- **FluxDown**: Trình quản lý tải xuống mã nguồn mở, miễn phí được thúc đẩy bởi Rust và Tokio. Hỗ trợ các giao thức HTTP/HTTPS, FTP, BitTorrent (magnet), eD2K, HLS và DASH. Tích hợp tiện ích mở rộng cho Chrome/Edge/Firefox và máy chủ MCP cho AI Agent.
- **yoinks**: Tiện ích dòng lệnh (yêu cầu Node 18+) sử dụng yt-dlp để tải video từ hơn 1.800 trang web. Cung cấp giao diện chọn định dạng và độ phân giải trực quan ngay trong terminal, tự động lưu tệp vào thư mục Downloads.
- **Submarine**: Khách hàng SSH & SFTP hiện đại cho Windows, macOS, Linux và Android. Hỗ trợ chia đôi màn hình phiên làm việc, truyền phát đầu vào (broadcast input) đến nhiều máy chủ cùng lúc, và đồng bộ hóa cấu hình không tri thức (zero-knowledge cloud sync) sử dụng mã hóa Argon2id + AES-256-GCM.
- **hey**: Công cụ tạo tải HTTP (HTTP load generator) hỗ trợ các endpoint HTTP2, cho phép cấu hình số lượng yêu cầu, mức độ đồng thời và giới hạn tốc độ (QPS).
- **navi**: Công cụ bảng tra cứu phím tắt/lệnh (cheatsheet) tương tác cho dòng lệnh, sử dụng fzf hoặc skim để gợi ý động các đối số trực tiếp trong terminal.

## Nguồn (7)
- [[2026-10-06_radar_Mathieu2301TradingView-API|Mathieu2301/TradingView-API]] · [link](https://github.com/Mathieu2301/TradingView-API)
- [[2026-10-04_radar_zerx-labFluxDown|zerx-lab/FluxDown]] · [link](https://github.com/zerx-lab/FluxDown)
- [[2026-10-02_radar_qbittorrentsearch-plugins|qbittorrent/search-plugins]] · [link](https://github.com/qbittorrent/search-plugins)
- [[2026-10-01_radar_rakyllhey|rakyll/hey]] · [link](https://github.com/rakyll/hey)
- [[2026-09-29_radar_denisidoronavi|denisidoro/navi]] · [link](https://github.com/denisidoro/navi)
- [[2026-09-29_radar_SinaXhpmSubmarine|SinaXhpm/Submarine]] · [link](https://github.com/SinaXhpm/Submarine)
- [[2026-10-04_radar_pablostanleyyoinks|pablostanley/yoinks]] · [link](https://github.com/pablostanley/yoinks)
