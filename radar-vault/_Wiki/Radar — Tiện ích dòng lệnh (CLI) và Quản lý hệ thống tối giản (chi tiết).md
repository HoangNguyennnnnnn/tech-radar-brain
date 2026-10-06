---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-06'
status: draft
source_count: 6
---

# Tiện ích dòng lệnh (CLI) và Quản lý hệ thống tối giản — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích dòng lệnh (CLI) và Quản lý hệ thống tối giản]] · 6 nguồn · 🗓 2026-09-30

## Tổng hợp đầy đủ

- **Trải nghiệm Terminal hiện đại**: *terminal-browser* là một trình duyệt thực thụ chạy bên trong terminal, cho phép các agent lập trình tương tác với web, hỗ trợ chia đôi màn hình và hoạt động qua SSH để xem trước các trang web trên máy chủ từ xa. *Submarine* là client SSH & SFTP hiện đại viết bằng Rust và Tauri, tích hợp terminal, SFTP, chuyển tiếp cổng (port forwarding), đồng bộ hóa thư mục mã hóa zero-knowledge và thư viện lệnh dùng chung trong một cửa sổ tab duy nhất.
- **Tiện ích hệ thống**: *Dust* (viết bằng Rust) là phiên bản trực quan hơn của lệnh `du`, hiển thị tỷ lệ phần trăm dung lượng đĩa bị chiếm dụng bằng các thanh biểu đồ màu sắc trực tiếp trên terminal. *navi* là công cụ tra cứu phím tắt/lệnh (cheatsheet) tương tác cho dòng lệnh, sử dụng fzf hoặc skim để gợi ý và thực thi nhanh các lệnh một dòng (one-liners). *Rift* là trình quản lý cửa sổ xếp gạch (tiling window manager) hiệu năng cao cho macOS, hỗ trợ nhiều kiểu bố cục (tiling, bspwm, floating, master-stack, scrolling columns) và chuyển đổi không gian làm việc bằng cử chỉ trackpad mà không cần tắt SIP.
- **Giải trí trên Terminal**: *MovieBox-Tui* cung cấp giao diện terminal để tìm kiếm, tải xuống và phát trực tuyến phim, chương trình truyền hình và truyền hình trực tiếp (IPTV) bằng các trình phát phương tiện cục bộ, hỗ trợ hiển thị ảnh bìa (cover art) trực tiếp trên terminal.

## Nguồn (6)
- [[2026-09-29_radar_denisidoronavi|denisidoro/navi]] · [link](https://github.com/denisidoro/navi)
- [[2026-09-29_radar_SinaXhpmSubmarine|SinaXhpm/Submarine]] · [link](https://github.com/SinaXhpm/Submarine)
- [[2026-09-28_radar_zenbu-labsterminal-browser|zenbu-labs/terminal-browser]] · [link](https://github.com/zenbu-labs/terminal-browser)
- [[2026-09-27_radar_bootandydust|bootandy/dust]] · [link](https://github.com/bootandy/dust)
- [[2026-09-25_radar_acsandmannrift|acsandmann/rift]] · [link](https://github.com/acsandmann/rift)
- [[2026-09-25_radar_mesamirhMovieBox-Tui|mesamirh/MovieBox-Tui]] · [link](https://github.com/mesamirh/MovieBox-Tui)

## Liên quan
- [[Radar — Tiện ích dòng lệnh & Quản lý kết nối (CLI & Network Utilities)]]
- [[Radar — Công cụ dòng lệnh, Tiện ích mạng & Tải xuống (CLI & Network Utilities)]]
- [[Radar — Công cụ Tiện ích & Tài liệu cho Lập trình viên]]