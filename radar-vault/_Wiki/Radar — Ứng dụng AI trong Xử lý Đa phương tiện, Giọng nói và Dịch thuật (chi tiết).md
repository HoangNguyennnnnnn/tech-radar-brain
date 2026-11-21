---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-11'
---

# Ứng dụng AI trong Xử lý Đa phương tiện, Giọng nói và Dịch thuật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Xử lý Đa phương tiện, Giọng nói và Dịch thuật]] · 5 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Dịch thuật Manga tự động**: `Koharu` tự động nhận diện vùng văn bản, bong bóng thoại và tạo mặt nạ dọn dẹp (cleanup masks). Sau đó, công cụ thực hiện inpainting để xóa chữ gốc và kết xuất chữ dịch theo định dạng dọc (CJK) hoặc từ phải qua trái (RTL), cho phép xuất tệp PSD nhiều lớp có thể chỉnh sửa. Hỗ trợ tăng tốc phần cứng qua CUDA, ROCm, Metal và Vulkan.
- **Nhập liệu giọng nói độ trễ thấp**: `FluidVoice` (v1.6.0) được thiết kế như một giải pháp thay thế cục bộ cho Wispr Flow trên macOS. Mô hình Fluid Intelligence chạy hoàn toàn trên thiết bị, không gửi dữ liệu ra ngoài và không cần khóa API.
- **Tổng hợp giọng nói kiểm soát cao**: `IndexTTS-2.5` hỗ trợ 5 ngôn ngữ (Trung, Anh, Nhật, Tây Ban Nha, Ả Rập), cho phép điều chỉnh tốc độ nói qua tham số `duration_factor` (0.5x–2.0x) và hỗ trợ triển khai sản xuất thông qua vLLM.
- **Tạo Slide chuyên nghiệp bằng AI**: `PPT Master` được tài trợ bởi Kimi, sử dụng mô hình Kimi K3 (cửa sổ ngữ cảnh 1 triệu token) để phân tích tài liệu nguồn, xây dựng cấu trúc nội dung và xuất ra tệp PPTX có thể chỉnh sửa trực tiếp trong Microsoft PowerPoint.

## Nguồn (5)
- [[2026-08-16_radar_mayocreamkoharu|mayocream/koharu]] · [link](https://github.com/mayocream/koharu)
- [[2026-08-15_radar_upscaylupscayl|upscayl/upscayl]] · [link](https://github.com/upscayl/upscayl)
- [[2026-08-14_radar_altic-devFluidVoice|altic-dev/FluidVoice]] · [link](https://github.com/altic-dev/FluidVoice)
- [[2026-08-13_radar_index-ttsindex-tts|index-tts/index-tts]] · [link](https://github.com/index-tts/index-tts)
- [[2026-08-13_radar_hugohe3ppt-master|hugohe3/ppt-master]] · [link](https://github.com/hugohe3/ppt-master)

## Liên quan
- [[Radar — Công cụ Tiện ích & Chuyển đổi dữ liệu hỗ trợ AI]]
- [[Radar — Ứng dụng AI chuyên biệt (Thị giác, Âm thanh, Giáo dục, Tự động hoá)]]