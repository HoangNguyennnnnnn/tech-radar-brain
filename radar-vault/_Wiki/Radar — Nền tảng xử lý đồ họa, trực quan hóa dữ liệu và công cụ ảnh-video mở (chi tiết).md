---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 9
---

# Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng xử lý đồ họa, trực quan hóa dữ liệu và công cụ ảnh-video mở]] · 9 nguồn · 🗓 2026-12-03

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
Hệ sinh thái công cụ đồ họa và xử lý đa phương tiện phát triển mạnh mẽ ở cả mảng thư viện phát triển và ứng dụng cho người dùng cuối:
**Thư viện phát triển:**
- **Trực quan hóa dữ liệu lớn:** deck.gl sử dụng WebGL2/WebGPU để chồng các lớp dữ liệu trực quan lên bản đồ với hiệu năng cao. Perspective là component Data Grid và Pivot Table xử lý luồng dữ liệu thời gian thực chạy trên WebAssembly (hỗ trợ bộ nhớ 64-bit cho dữ liệu >4GB).
- **Thị giác máy tính & Hoạt ảnh:** Kornia tích hợp hơn 1.200 toán tử xử lý ảnh vi phân tận dụng GPU trong PyTorch. Motion (trước đây là Framer Motion) cung cấp thư viện tạo chuyển động chuẩn 120fps cho React, JavaScript và Vue.
**Ứng dụng đa phương tiện:**
- **Biên tập Video & Ảnh:** Concat là phần mềm chỉnh sửa video đa nền tảng chạy engine Rust cục bộ, hỗ trợ tự động phụ đề, AI cutout và tích hợp API JSON-RPC/MCP để tự động hóa. CalibRaw hỗ trợ chỉnh sửa ảnh RAW tăng tốc GPU tích hợp các công cụ AI chọn vùng/xóa vật thể chạy offline. OpenScreen cung cấp giải pháp quay màn hình và tạo video demo sản phẩm miễn phí.
- **Công cụ chuyên dụng:** ScanRuler cho phép phân tích tệp 3D scan, đo độ lệch CAD và tạo tệp STEP ngay trên trình duyệt mà không cần tải dữ liệu lên server. Spektrafilm là mô hình mô phỏng quang phổ giúp tái tạo chính xác quá trình rọi rửa và quét phim chụp ảnh analog.
---
Nâng cấp công nghệ trong lĩnh vực xử lý đồ họa, hình ảnh và trực quan hóa dữ liệu:
- **deck.gl**: Framework hiển thị dữ liệu quy mô lớn hiệu năng cao hỗ trợ [[Radar — Công cụ Trực quan hóa Dữ liệu & Đồ họa Web Mức cao|WebGL2]]/WebGPU, cho phép chồng xếp các lớp dữ liệu trực quan (icon, polygon, text) trên nhiều chế độ xem.
- **perspective-dev/perspective**: Thành phần lưới dữ liệu (data grid) và bảng xoay (pivot table) mã nguồn mở dành cho dữ liệu thời gian thực. Engine truy vấn bằng C++ biên dịch sang WebAssembly (hỗ trợ memory64 cho dữ liệu >4GB trong trình duyệt) hoặc chạy trên Python/Rust.
- **CalibRaw**: Phần mềm chỉnh sửa ảnh RAW mã nguồn mở đa nền tảng (Linux, Android, Windows, macOS). Xử lý qua GPU (Vulkan, Direct3D 12, Metal), tích hợp các mô hình AI cục bộ để tạo mặt nạ (mask) tách chủ thể/bầu trời, xóa vật thể và giảm nhiễu ISO cao.
- **ScanRuler**: Công cụ đo đạc và ngược quy trình 3D (reverse engineering) chạy trực tiếp trong trình duyệt, xử lý tệp quét 3D local mà không gửi dữ liệu ra bên ngoài.
- **spektrafilm**: Mô phỏng vật lý quá trình chụp và rửa ảnh phim analog dựa trên dữ liệu quang phổ (spectroscopic data) triển khai bằng Python và Vulkan.
- **Kornia**: Thư viện thị giác máy tính vi phân cho PyTorch với hơn 1.200 toán tử (operator), hỗ trợ tính toán song song trên GPU cho các bài toán hình học Không gian AI (Spatial AI).
- **Motion**: Thư viện diễn họa animation hiện đại mã nguồn mở cho JavaScript, React (thay thế cho Framer Motion) và Vue, kết hợp giữa JavaScript API và API trình duyệt gốc.
Các công cụ cốt lõi phục vụ việc tính toán đồ họa, [[Radar — AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D-4D|xử lý hình ảnh]] không gian và hiển thị dữ liệu lớn:
- **[[Thị giác Máy tính]] Vi phân (Spatial AI)**: `Kornia` cung cấp hơn 1.200 toán tử vi phân hỗ trợ hình học camera, RANSAC, phát hiện đặc trưng, phép biến đổi màu sắc... chạy trực tiếp trên GPU, tích hợp sâu vào quy trình PyTorch.
- **Trực quan hóa Dữ liệu & Luồng dữ liệu (Data Visualization)**: `deck.gl` giúp biến đổi dữ liệu JSON thành các lớp trực quan (icon, polygon, text) trên nền WebGL2/WebGPU; `Perspective` sử dụng C++ biên dịch sang WebAssembly (hỗ trợ 64-bit memory64 cho dữ liệu >4GB trong trình duyệt) để tạo các bảng dữ liệu, biểu đồ tương tác cập nhật theo thời gian thực từ Apache Arrow, CSV hoặc JSON.
- **Đo đạc 3D & Hoạt họa Web**: `ScanRuler` chạy cục bộ trong trình duyệt cho phép khớp hình học (mặt cầu, hình trụ, mặt phẳng) vào dữ liệu quét 3D để đo sai số so với bản vẽ CAD hoặc dựng lại khối STEP solid. `Motion` (tên mới của Framer Motion) kết hợp JavaScript với API trình duyệt gốc để đạt hiệu suất hoạt họa 120fps tăng tốc qua GPU.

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
