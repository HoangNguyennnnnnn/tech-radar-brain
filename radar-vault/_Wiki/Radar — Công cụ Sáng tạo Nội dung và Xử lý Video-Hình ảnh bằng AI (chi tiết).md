---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-27
---

# Công cụ Sáng tạo Nội dung và Xử lý Video/Hình ảnh bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Sáng tạo Nội dung và Xử lý Video-Hình ảnh bằng AI]] · 5 nguồn · 🗓 2026-09-27

## Tổng hợp đầy đủ

- **Suy luận và Huấn luyện Cục bộ**: `stable-diffusion.cpp` (tin 20) mang lại khả năng chạy các mô hình sinh ảnh và video như FLUX.2, Wan2.1, Qwen-Image-2.1 trên CPU/GPU bằng C/C++ dựa trên ggml. `Spirula Studio` (tin 35) là bộ công cụ huấn luyện 3D Gaussian Splatting độc lập, chạy qua Vulkan/CUDA, cực kỳ tiết kiệm VRAM (chạy 10 triệu Gaussians chỉ với 8GB VRAM) và tích hợp sẵn SfM, AI masking.
- **Không gian làm việc cho Nhà sáng tạo**: `OpenCreator` (tin 50) (trước đây là KrillinAI) là không gian làm việc AI nguồn mở tích hợp Codex CLI để tạo video, hình ảnh, giọng nói, avatar và dịch thuật video cục bộ.
- **Biên tập Video hướng Agent**: `Diffusion Studio` (tin 51) là trình biên tập video chuyên nghiệp được thiết kế cho agent, nơi mọi thao tác chỉnh sửa của agent được chuyển thành mã nguồn và ngược lại. `AutoClip` (tin 52) sử dụng mô hình Qwen để tự động tải video từ YouTube/Bilibili, phân tích nội dung, cắt lát thông minh và tạo các video highlight tổng hợp thông qua hàng đợi Celery/[[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]].

## Nguồn (5)
- [[2026-09-26_radar_leejetstable-diffusioncpp|leejet/stable-diffusion.cpp]] · [link](https://github.com/leejet/stable-diffusion.cpp)
- [[2026-09-25_radar_harry7557558spirula-studio|harry7557558/spirula-studio]] · [link](https://github.com/harry7557558/spirula-studio)
- [[2026-09-22_radar_krillinaiOpenCreator|krillinai/OpenCreator]] · [link](https://github.com/krillinai/OpenCreator)
- [[2026-09-22_radar_diffusionstudioeditor|diffusionstudio/editor]] · [link](https://github.com/diffusionstudio/editor)
- [[2026-09-22_radar_zhouxiaokaautoclip|zhouxiaoka/autoclip]] · [link](https://github.com/zhouxiaoka/autoclip)