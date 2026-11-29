---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-29'
status: draft
source_count: 9
---

# Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh/video mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở]] · 9 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Các công cụ trực quan hóa dữ liệu và xử lý đồ họa mã nguồn mở đang ghi nhận nhiều cải tiến về hiệu năng tính toán. Đối với dữ liệu lớn và real-time: deck.gl (Bài 2) sử dụng WebGL2/WebGPU để hiển thị hàng triệu điểm dữ liệu theo dạng lớp (layers); trong khi Perspective (Bài 5) kết hợp engine C++ biên dịch sang WebAssembly để hỗ trợ bảng dữ liệu pivot và biểu đồ streaming với tập dữ liệu vượt quá 4GB ngay trong trình duyệt.

Trong mảng xử lý hình ảnh và thị giác máy tính: Kornia (Bài 28) cung cấp hơn 1.200 toán tử thị giác vi phân trên PyTorch, hỗ trợ xử lý ảnh theo lô trên GPU. CalibRaw (Bài 24) là trình biên tập ảnh RAW đa nền tảng (Linux, Android, Windows, macOS) hỗ trợ gia tốc GPU (Vulkan/Metal) và tích hợp công cụ AI chọn vùng/khử nhiễu cục bộ. Spektrafilm (Bài 26) tập trung mô phỏng phổ vật lý của các dòng phim chụp ảnh analog từ dữ liệu quang phổ của nhà sản xuất.

Về công cụ dựng phim và đa phương tiện: Concat (Bài 32) là phần mềm dựng phim mã nguồn mở thay thế CapCut, chạy engine Rust cục bộ với khả năng tự động tạo phụ đề và tách nền bằng AI offline. Motion (Bài 29) phát hành thư viện hoạt họa mượt mà (120fps) cho React và Vue. ScanRuler (Bài 23) hỗ trợ kiểm tra và đo đạc file quét 3D ngay trên trình duyệt. Cuối cùng, OpenScreen (Bài 25) cung cấp giải pháp ghi màn hình tạo demo sản phẩm hoàn toàn miễn phí thay thế Screen Studio.

---

## Nguồn (9)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)

## Liên quan
- [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao]]