---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-02
---

# Thư viện Đồ hoạ, Trực quan hoá Dữ liệu và Xử lý Ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thư viện Đồ hoạ, Trực quan hoá Dữ liệu và Xử lý Ảnh]] · 7 nguồn · 🗓 2026-12-02

## Tổng hợp đầy đủ

Nâng cấp công nghệ trong lĩnh vực xử lý đồ họa, hình ảnh và trực quan hóa dữ liệu:
- **deck.gl**: Framework hiển thị dữ liệu quy mô lớn hiệu năng cao hỗ trợ [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao|WebGL2]]/WebGPU, cho phép chồng xếp các lớp dữ liệu trực quan (icon, polygon, text) trên nhiều chế độ xem.
- **perspective-dev/perspective**: Thành phần lưới dữ liệu (data grid) và bảng xoay (pivot table) mã nguồn mở dành cho dữ liệu thời gian thực. Engine truy vấn bằng C++ biên dịch sang WebAssembly (hỗ trợ memory64 cho dữ liệu >4GB trong trình duyệt) hoặc chạy trên Python/Rust.
- **CalibRaw**: Phần mềm chỉnh sửa ảnh RAW mã nguồn mở đa nền tảng (Linux, Android, Windows, macOS). Xử lý qua GPU (Vulkan, Direct3D 12, Metal), tích hợp các mô hình AI cục bộ để tạo mặt nạ (mask) tách chủ thể/bầu trời, xóa vật thể và giảm nhiễu ISO cao.
- **ScanRuler**: Công cụ đo đạc và ngược quy trình 3D (reverse engineering) chạy trực tiếp trong trình duyệt, xử lý tệp quét 3D local mà không gửi dữ liệu ra bên ngoài.
- **spektrafilm**: Mô phỏng vật lý quá trình chụp và rửa ảnh phim analog dựa trên dữ liệu quang phổ (spectroscopic data) triển khai bằng Python và Vulkan.
- **Kornia**: Thư viện thị giác máy tính vi phân cho PyTorch với hơn 1.200 toán tử (operator), hỗ trợ tính toán song song trên GPU cho các bài toán hình học Không gian AI (Spatial AI).
- **Motion**: Thư viện diễn họa animation hiện đại mã nguồn mở cho JavaScript, React (thay thế cho Framer Motion) và Vue, kết hợp giữa JavaScript API và API trình duyệt gốc.

---

## Nguồn (7)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)