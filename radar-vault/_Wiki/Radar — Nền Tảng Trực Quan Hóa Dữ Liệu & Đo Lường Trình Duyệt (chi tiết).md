---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-30'
status: draft
source_count: 4
---

# Nền Tảng Trực Quan Hóa Dữ Liệu & Đo Lường Trình Duyệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền Tảng Trực Quan Hóa Dữ Liệu & Đo Lường Trình Duyệt]] · 4 nguồn · 🗓 2026-11-27

## Tổng hợp đầy đủ

- **Dựng hình & Phân tích Dữ liệu Lớn:**
  - `deck.gl` (Bài 2) khung làm việc hỗ trợ WebGL2/WebGPU giúp trực quan hóa tập dữ liệu lớn dưới dạng các lớp đồ họa (icon, polygon, text) kết hợp bản đồ.
  - Perspective (Bài 5) thành phần lưới dữ liệu và bảng xoay (pivot table) thời gian thực dành cho tập dữ liệu lớn. Engine chạy trên WebAssembly (hỗ trợ memory64 cho dữ liệu >4GB) hoặc phía server (Python, Rust) tương tác trực tiếp với Apache Arrow, CSV, JSON.
- **Đo lường & Dựng hình Kỹ thuật:**
  - ScanRuler (Bài 24) ứng dụng web chạy hoàn toàn cục bộ trên trình duyệt cho phép khớp các hình khối (cầu, trụ, mặt phẳng), đo độ lệch so với file CAD và chuyển đổi dữ liệu scan 3D thành thể tích STEP (Reverse engineering).
  - OpenScreen (Bài 25) công cụ quay màn hình mã nguồn mở miễn phí 100%, ghi lại cửa sổ/màn hình, micro, âm thanh hệ thống và webcam overlay phục vụ làm video hướng dẫn và demo sản phẩm.

---

## Nguồn (4)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)

## Liên quan
- [[Radar — Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở]]
- [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao]]