---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-11-27
status: draft
source_count: 6
---

# Công Cụ Xử Lý Hình Ảnh, Video & Đồ Họa Cục Bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công Cụ Xử Lý Hình Ảnh, Video & Đồ Họa Cục Bộ]] · 6 nguồn · 🗓 2026-11-27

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

## Nguồn (6)
- [[2026-11-21_radar_FlashML-orgFreeVideo|FlashML-org/FreeVideo]] · [link](https://github.com/FlashML-org/FreeVideo)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
