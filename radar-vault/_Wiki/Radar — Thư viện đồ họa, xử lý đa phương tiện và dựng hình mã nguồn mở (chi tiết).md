---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-25'
status: draft
source_count: 9
---

# Thư viện đồ họa, xử lý đa phương tiện và dựng hình mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thư viện đồ họa, xử lý đa phương tiện và dựng hình mã nguồn mở]] · 9 nguồn · 🗓 2026-11-21

## Tổng hợp đầy đủ

Hệ sinh thái công cụ đồ họa và xử lý đa phương tiện phát triển mạnh mẽ ở cả mảng thư viện phát triển và ứng dụng cho người dùng cuối:

**Thư viện phát triển:**
- **Trực quan hóa dữ liệu lớn:** deck.gl sử dụng WebGL2/WebGPU để chồng các lớp dữ liệu trực quan lên bản đồ với hiệu năng cao. Perspective là component Data Grid và Pivot Table xử lý luồng dữ liệu thời gian thực chạy trên WebAssembly (hỗ trợ bộ nhớ 64-bit cho dữ liệu >4GB).
- **Thị giác máy tính & Hoạt ảnh:** Kornia tích hợp hơn 1.200 toán tử xử lý ảnh vi phân tận dụng GPU trong PyTorch. Motion (trước đây là Framer Motion) cung cấp thư viện tạo chuyển động chuẩn 120fps cho React, JavaScript và Vue.

**Ứng dụng đa phương tiện:**
- **Biên tập Video & Ảnh:** Concat là phần mềm chỉnh sửa video đa nền tảng chạy engine Rust cục bộ, hỗ trợ tự động phụ đề, AI cutout và tích hợp API JSON-RPC/MCP để tự động hóa. CalibRaw hỗ trợ chỉnh sửa ảnh RAW tăng tốc GPU tích hợp các công cụ AI chọn vùng/xóa vật thể chạy offline. OpenScreen cung cấp giải pháp quay màn hình và tạo video demo sản phẩm miễn phí.
- **Công cụ chuyên dụng:** ScanRuler cho phép phân tích tệp 3D scan, đo độ lệch CAD và tạo tệp STEP ngay trên trình duyệt mà không cần tải dữ liệu lên server. Spektrafilm là mô hình mô phỏng quang phổ giúp tái tạo chính xác quá trình rọi rửa và quét phim chụp ảnh analog.

---

## Nguồn (9)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)

## Liên quan
- [[Radar — Công nghệ Thị giác Máy tính, Đồ hoạ và Trực quan hoá Dữ liệu]]
- [[Radar — Công cụ Phát triển Phần mềm, Hạ tầng Hệ thống & Trực quan hóa Dữ liệu]]