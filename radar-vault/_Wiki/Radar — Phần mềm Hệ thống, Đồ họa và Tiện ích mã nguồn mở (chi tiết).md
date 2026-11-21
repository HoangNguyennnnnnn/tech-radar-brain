---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-08'
---

# Phần mềm Hệ thống, Đồ họa và Tiện ích mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần mềm Hệ thống, Đồ họa và Tiện ích mã nguồn mở]] · 15 nguồn · 🗓 2026-08-12

## Tổng hợp đầy đủ

- **Công cụ hệ thống và Tiện ích**:
  - `uutils/coreutils` đặt mục tiêu thay thế hoàn toàn GNU [[Radar — Công cụ & Hạ tầng mã nguồn mở hiệu năng cao bằng Rust|coreutils]] bằng Rust, đảm bảo đầu ra (stdout và error code) khớp chính xác tuyệt đối và đã được cài đặt mặc định trên Ubuntu từ bản 25.10.
  - `kanata` là công cụ ánh xạ lại bàn phím (keyboard remapper) đa nền tảng, cho phép tùy biến các phím chức năng nâng cao như tap-hold, macros và gán nhiều lớp (layers) chức năng tương tự phím Shift.
  - `Impactor` hỗ trợ sideload ứng dụng iOS/iPadOS/tvOS mã nguồn mở trên macOS, Linux và Windows bằng Apple ID cá nhân, tự động tạo file pairing cho SideStore và LiveContainer.
  - `pangolin` là nền tảng truy cập từ xa dựa trên WireGuard, kết hợp tính năng reverse-proxy và VPN để vượt tường lửa (NAT traversal) mà không cần IP tĩnh.
  - `reactive-resume` là trình xây dựng CV bảo mật, không quảng cáo, cho phép tự lưu trữ (self-host) và xuất file PDF trực tiếp.
- **Đồ họa, Thiết kế và Đa phương tiện**:
  - `SD.Next` hỗ trợ tải mô hình tự động, cân bằng tải động giữa CPU/GPU và giảm tới 4 lần dung lượng VRAM nhờ cơ chế lượng tử hóa SDNQ mà không làm giảm chất lượng ảnh.
  - `manim` (phiên bản ManimGL của 3Blue1Brown) là công cụ lập trình hoạt ảnh toán học chính xác chạy trên Python 3.10+, yêu cầu FFmpeg và OpenGL.
  - `OpenCADStudio` hỗ trợ các lệnh vẽ hình học cơ bản (LINE, PLINE, CIRCLE) và dựng hình 3D (EXTRUDE, REVOLVE, LOFT), xuất file STL, STEP, OBJ và in layout ra PDF.
  - `bilibili-video-downloader` sử dụng Tauri v2 để tải video B站 (hỗ trợ video 8K, Dolby Vision, âm thanh lossless), tự động cạo thông tin NFO, tải phụ đề/danmaku và đánh dấu phân đoạn quảng cáo.
  - `arnis` xử lý dữ liệu địa lý từ OpenStreetMap và dữ liệu độ cao để tái dựng bản đồ thế giới thực (địa hình, kiến trúc) vào game Minecraft với độ chi tiết cao.
- **Phân tích và Tài liệu**:
  - `web-check` là công cụ OSINT toàn diện giúp phân tích kiến trúc máy chủ, cấu hình bảo mật, chứng chỉ SSL, bản đồ trang và hiệu suất của bất kỳ website nào.
  - `github/docs` là kho lưu trữ mã nguồn mở của trang tài liệu GitHub Docs, duy trì cơ chế đồng bộ liên tục giữa kho công khai (public) và kho nội bộ (private).
  - `fast-flights` cung cấp thư viện Python cạo dữ liệu Google Flights nhanh chóng dựa trên chuỗi Protobuf mã hóa Base64.
  - `project-based-learning` tổng hợp danh sách các hướng dẫn lập trình theo dự án thực tế (build từ đầu) trên nhiều ngôn ngữ phổ biến.

## Nguồn (15)
- [[2026-08-11_radar_practical-tutorialsproject-bas|practical-tutorials/project-based-learning]] · [link](https://github.com/practical-tutorials/project-based-learning)
- [[2026-08-11_radar_jaywcjloveawesome-mac|jaywcjlove/awesome-mac]] · [link](https://github.com/jaywcjlove/awesome-mac)
- [[2026-08-11_radar_jtrookanata|jtroo/kanata]] · [link](https://github.com/jtroo/kanata)
- [[2026-08-11_radar_alacrittyalacritty|alacritty/alacritty]] · [link](https://github.com/alacritty/alacritty)
- [[2026-08-11_radar_Fredolxopen-tv|Fredolx/open-tv]] · [link](https://github.com/Fredolx/open-tv)
- [[2026-08-11_radar_AWeirdDevflights|AWeirdDev/flights]] · [link](https://github.com/AWeirdDev/flights)
- [[2026-08-11_radar_3b1bmanim|3b1b/manim]] · [link](https://github.com/3b1b/manim)
- [[2026-08-09_radar_vladmandicsdnext|vladmandic/sdnext]] · [link](https://github.com/vladmandic/sdnext)
- [[2026-08-09_radar_lanyeeeebilibili-video-downloa|lanyeeee/bilibili-video-downloader]] · [link](https://github.com/lanyeeee/bilibili-video-downloader)
- [[2026-08-09_radar_louis-earnis|louis-e/arnis]] · [link](https://github.com/louis-e/arnis)
- [[2026-08-09_radar_lissy93web-check|lissy93/web-check]] · [link](https://github.com/lissy93/web-check)
- [[2026-08-09_radar_fosrlpangolin|fosrl/pangolin]] · [link](https://github.com/fosrl/pangolin)
- [[2026-08-09_radar_githubdocs|github/docs]] · [link](https://github.com/github/docs)
- [[2026-08-09_radar_RustPythonRustPython|RustPython/RustPython]] · [link](https://github.com/RustPython/RustPython)
- [[2026-08-09_radar_clarationImpactor|claration/Impactor]] · [link](https://github.com/claration/Impactor)

## Liên quan
- [[Radar — Công cụ tiện ích & Hệ thống]]
- [[Radar — Công cụ Hệ thống và Tiện ích Mã nguồn mở]]
- [[Radar — Phần mềm Mã nguồn mở và Tiện ích hệ thống]]
- [[Radar — Công cụ mã nguồn mở thay thế ứng dụng phổ biến]]