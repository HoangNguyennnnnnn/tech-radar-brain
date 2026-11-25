---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-11-25
status: draft
source_count: 6
---

# Phần mềm Biên tập Video, Hình ảnh và Sáng tạo Đa phương tiện Cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phần mềm Biên tập Video, Hình ảnh và Sáng tạo Đa phương tiện Cục bộ]] · 6 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Sự kết hợp giữa công nghệ AI và công cụ đồ họa mã nguồn mở tạo ra các phần mềm sáng tạo đa phương tiện không phụ thuộc vào điện toán đám mây:
- **Tạo và Biên tập Video**: `FreeVideo` sử dụng kiến trúc Video DeltaNet (VDN) để chạy mô hình MiniMax H3 tạo video/ảnh trên phần cứng phổ thông (8GB VRAM/16GB RAM), hỗ trợ tích hợp với Claude Code/Codex để dựng video tự động. `Concat` là phần mềm dựng phim đa nền tảng viết bằng Rust, thay thế CapCut với các tính năng tự tạo phụ đề, xóa nền, tạo giọng nói chạy offline hoàn toàn.
- **Xử lý Ảnh & Thiết kế Canvas**: `CalibRaw` tận dụng Vulkan/Direct3D 12/Metal trên GPU để xử lý file ảnh RAW không phá hủy, tích hợp các mô hình AI chọn vùng trời, tách chủ thể và giảm nhiễu cục bộ. `Doop` tạo ra không gian thiết kế chung (multiplayer canvas) hỗ trợ HTML iframe, nơi con người và AI Agent (qua kết nối MCP) có thể thiết kế giao diện cùng lúc.
- **Quay phim demo & Mô phỏng quang phổ**: `OpenScreen` cung cấp công cụ quay màn hình góc nhìn chuyên nghiệp thay thế các dịch vụ trả phí; `spektrafilm` ứng dụng dữ liệu quang phổ thực tế để mô phỏng chính xác quá trình rủi phim, in và quét ảnh analog bằng Python/Vulkan.

---

## Nguồn (6)
- [[2026-11-21_radar_FlashML-orgFreeVideo|FlashML-org/FreeVideo]] · [link](https://github.com/FlashML-org/FreeVideo)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-04_radar_Duecki1CalibRaw|Duecki1/CalibRaw]] · [link](https://github.com/Duecki1/CalibRaw)
- [[2026-11-03_radar_siddharthvaddemopenscreen|siddharthvaddem/openscreen]] · [link](https://github.com/siddharthvaddem/openscreen)
- [[2026-11-03_radar_jub0tConcat|jub0t/Concat]] · [link](https://github.com/jub0t/Concat)
- [[2026-11-03_radar_andreavolpatospektrafilm|andreavolpato/spektrafilm]] · [link](https://github.com/andreavolpato/spektrafilm)
