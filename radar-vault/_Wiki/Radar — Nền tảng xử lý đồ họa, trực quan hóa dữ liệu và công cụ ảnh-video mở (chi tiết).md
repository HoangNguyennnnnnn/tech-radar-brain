---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-11-30
status: draft
source_count: 9
---

# Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh/video mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở]] · 9 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Dưới đây là bản ghi chú tổng hợp công nghệ đã được tích hợp đầy đủ thông tin mới và giữ nguyên toàn bộ dữ liệu, tên riêng, nguồn từ bản cũ:

### **Trực quan hóa dữ liệu lớn & Tính toán hiệu năng cao**
- **deck.gl (Bài 2):** Sử dụng WebGL2/WebGPU để hiển thị hàng triệu điểm dữ liệu theo dạng lớp (layers), chuyên về dựng hình dữ liệu bản đồ và dữ liệu không gian lớn.
- **Perspective (Bài 5):** Tích hợp engine truy vấn streaming viết bằng C++ biên dịch sang WebAssembly (hỗ trợ memory64 cho tập dữ liệu vượt quá 4GB ngay trong trình duyệt), hỗ trợ hiển thị bảng dữ liệu pivot và biểu đồ WebGL thời gian thực.

### **Xử lý hình ảnh & Thị giác máy tính**
- **Kornia (Bài 28):** Thư viện thị giác máy tính cung cấp hơn 1.200 toán tử vi phân trên PyTorch, hỗ trợ tính toán đại số hình học, xử lý ảnh theo lô (batched transformation) và tăng tốc tính toán trên GPU.
- **CalibRaw (Bài 24):** Phần mềm xử lý/biên tập ảnh RAW mã nguồn mở đa nền tảng (Linux, Android, Windows, macOS). Tận dụng Vulkan/Metal/Direct3D 12 để chạy cục bộ các mô hình AI giúp chọn chủ thể, tách nền trời và khử nhiễu ISO cao.
- **Spektrafilm (Bài 26):** Mô hình mô phỏng dựa trên quang phổ vật lý thực tế từ dữ liệu phim analog của nhà sản xuất, tính toán các hiệu ứng quét (scan), in và âm bản thông qua Python/Vulkan/Rust.

### **Dựng phim, Đa phương tiện & Hoạt họa**
- **Concat (Bài 32):** Phần mềm dựng phim mã nguồn mở thay thế CapCut, chạy engine Rust cục bộ với khả năng tự động tạo phụ đề và tách nền bằng AI offline.
- **Motion (Bài 29):** Thư viện hoạt họa nhẹ hỗ trợ React, Vue và JS thuần, kết hợp giữa JavaScript API và browser API cho tốc độ dựng hình mượt mà 120fps.
- **ScanRuler (Bài 23):** Hỗ trợ kiểm tra và đo đạc file quét 3D ngay trên trình duyệt.
- **OpenScreen (Bài 25):** Cung cấp giải pháp ghi màn hình tạo demo sản phẩm hoàn toàn miễn phí thay thế Screen Studio.

## Nguồn (9)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
