---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 8
---

# Công Cụ Xử Lý Hình Ảnh, Video & Đồ Họa Cục Bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công Cụ Xử Lý Hình Ảnh, Video & Đồ Họa Cục Bộ]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Tạo và Chỉnh sửa Video:**
  - FreeVideo (Bài 18) tích hợp kiến trúc Video DeltaNet (VDN), giúp chạy mô hình MiniMax H3 tạo video và ảnh (lên tới 16 MP) cục bộ với yêu cầu phần cứng tối thiểu 8 GB VRAM và 16 GB RAM. Hỗ trợ giao diện dòng thời gian và AI agent tự sáng tạo video.
  - Concat (Bài 31) là công cụ thay thế CapCut mã nguồn mở, đa nền tảng, dựa trên Rust engine và GPU compositor. Hỗ trợ tự động tạo phụ đề, chuyển văn bản thành giọng nói, xóa nền offline.
- **Xử lý Ảnh & Thị giác Máy tính:**
  - CalibRaw (Bài 23) trình chỉnh sửa ảnh RAW mã nguồn mở miễn phí cho Linux, Android, Windows và macOS. Sử dụng gia tốc GPU (Vulkan, Direct3D 12, Metal) và mô hình AI cục bộ để tạo mask mặt bằng/bầu trời, tách vật thể và khử nhiễu ISO cao.
  - Spektrafilm (Bài 33) mô hình hóa vật lý dựa trên dữ liệu quang phổ từ nhà sản xuất để tái tạo chính xác quá trình ảnh phim analog, âm bản và in ảnh scan.
  - Kornia (Bài 27) thư viện thị giác máy tính vi phân (differentiable CV) cho PyTorch chứa hơn 1.200 toán tử xử lý hình ảnh, biến đổi hình học, RANSAC và ước lượng camera.
  - Motion (Bài 28) thư viện hoạt ảnh hiện đại cho React, JavaScript và Vue hỗ trợ GPU-accelerated 120fps.
---
Sự kết hợp giữa công nghệ AI và công cụ đồ họa mã nguồn mở tạo ra các phần mềm sáng tạo đa phương tiện không phụ thuộc vào điện toán đám mây:
- **Tạo và Biên tập Video**: `FreeVideo` sử dụng kiến trúc Video DeltaNet (VDN) để chạy mô hình MiniMax H3 tạo video/ảnh trên phần cứng phổ thông (8GB VRAM/16GB RAM), hỗ trợ tích hợp với Claude Code/Codex để dựng video tự động. `Concat` là phần mềm dựng phim đa nền tảng viết bằng Rust, thay thế CapCut với các tính năng tự tạo phụ đề, xóa nền, tạo giọng nói chạy offline hoàn toàn.
- **Xử lý Ảnh & Thiết kế Canvas**: `CalibRaw` tận dụng Vulkan/Direct3D 12/Metal trên GPU để xử lý file ảnh RAW không phá hủy, tích hợp các mô hình AI chọn vùng trời, tách chủ thể và giảm nhiễu cục bộ. `Doop` tạo ra không gian thiết kế chung (multiplayer canvas) hỗ trợ HTML iframe, nơi con người và AI Agent (qua kết nối MCP) có thể thiết kế giao diện cùng lúc.
- **Quay phim demo & Mô phỏng quang phổ**: `OpenScreen` cung cấp công cụ quay màn hình góc nhìn chuyên nghiệp thay thế các dịch vụ trả phí; `spektrafilm` ứng dụng dữ liệu quang phổ thực tế để mô phỏng chính xác quá trình rủi phim, in và quét ảnh analog bằng Python/Vulkan.
Công nghệ sáng tạo nội dung truyền thông bằng AI đang dịch chuyển mạnh sang các công cụ xử lý cục bộ (local-first) không phụ thuộc vào điện toán đám mây. Dự án FreeVideo triển khai mô hình tạo video MiniMax H3 trên máy tính cá nhân với yêu cầu phần cứng tối thiểu 8 GB VRAM. Công cụ hỗ trợ tạo video kéo dài hơn 1 phút, tích hợp xem trước tốc độ cao, hỗ trợ thao tác tự động từ agent và cho phép khôi phục nguyên vẹn cấu hình prompt/seed khi kéo tệp video vào ComfyUI.
Đối với lĩnh vực biên tập video và hình ảnh, Concat ra mắt như một phần mềm thay thế CapCut mã nguồn mở, chạy đa nền tảng bằng engine Rust và GPU compositor. Công cụ tích hợp sẵn các mô hình AI chạy offline cho phép tự động tạo phụ đề, chuyển văn bản thành giọng nói (TTS) và tách nền không để lại watermark. Trong khi đó, CalibRaw mang đến trình chỉnh sửa ảnh RAW miễn phí tăng tốc qua GPU (Vulkan/Direct3D 12/Metal) cho Linux, Android, Windows và macOS, tích hợp các công cụ AI nội cục để tách mặt đất/bầu trời, khử nhiễu ISO cao và xóa vật thể.
Ở khía cạnh nghiên cứu kỹ thuật thị giác máy tính, Kornia củng cố vị thế là thư viện toán học vi phân tiêu chuẩn trong hệ sinh thái PyTorch với hơn 1.200 toán tử xử lý ảnh, hình học không gian và tính toán tham số theo lô (batched parameters) trực tiếp trên GPU. Ở mảng mô phỏng đồ họa, dự án Spektrafilm sử dụng dữ liệu quang phổ từ các bản thông số kỹ thuật của nhà sản xuất phim để xây dựng mô hình mô phỏng vật lý chính xác cho toàn bộ quy trình từ phim âm bản, in ấn đến quét ảnh analog.
Các công cụ xử lý đồ họa và video đang đẩy mạnh khả năng tính toán trên phần cứng tiêu dùng:
- **Sinh & Biên tập Video:** *FreeVideo* cho phép tạo video AI nội bộ sử dụng mô hình MiniMax H3 trên phần cứng máy tính phổ thông (từ 8 GB VRAM và 16 GB RAM), hỗ trợ đại lý AI tự làm video và chỉnh sửa trên timeline; *Concat* là phần mềm biên tập video mã nguồn mở (Rust engine + GPU compositor) thay thế CapCut, chạy hoàn toàn offline cho các tính năng tự tạo phụ đề, tách nền, tạo giọng nói và xuất video 4K không dính watermark; *OpenScreen* là công cụ quay màn hình và tạo video demo sản phẩm miễn phí (thay thế Screen Studio).
- **Chỉnh sửa Ảnh & Thị giác Máy tính:** *CalibRaw* là phần mềm chỉnh sửa ảnh RAW phi phá hủy trên Linux, Android, Windows, macOS sử dụng tăng tốc GPU (Vulkan/Metal/D3D12) tích hợp mô hình AI nội bộ để chọn chủ thể, tách nền trời và khử nhiễu; *spektrafilm* nghiên cứu mô phỏng phổ vật lý của các dòng phim cuộn analog dựa trên dữ liệu quang phổ từ nhà sản xuất; *Kornia* cung cấp thư viện xử lý ảnh và hình học vi phân với hơn 1.200 toán tử chạy trực tiếp trên GPU trong hệ sinh thái PyTorch.

## Nguồn (8)
- [[2026-11-21_radar_FlashML-orgFreeVideo|FlashML-org/FreeVideo]] · [link](https://github.com/FlashML-org/FreeVideo)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
