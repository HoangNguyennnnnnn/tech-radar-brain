---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-18'
---

# Khung chạy mô hình khuếch tán trên trình duyệt Diffusers.js — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung chạy mô hình khuếch tán trên trình duyệt Diffusers.js]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Hugging Face]] công bố thư viện [[Radar — Khung chạy mô hình khuếch tán trên trình duyệt Diffusers.js|Diffusers.js]], cho phép thực hiện tạo, chỉnh sửa, nâng cấp hình ảnh, dựng video ngắn và sáng tác nhạc ngay trên trình duyệt web thông qua GPU của thiết bị cá nhân. Khung phần mềm này sử dụng các kernel WebGPU tối ưu từ `@huggingface/kernels`, loại bỏ hoàn toàn yêu cầu gửi dữ liệu về máy chủ hoặc sử dụng API key.

[[Radar — Khung chạy mô hình khuếch tán trên trình duyệt Diffusers.js|Diffusers.js]] hỗ trợ 8 họ mô hình chính: tạo và xử lý ảnh với Qwen-Image 2.1, FLUX.3 Klein, Ideogram 4.6, DreamLite, Bonsai Image, Kandinsky ImageSR 2.0; tạo video với Wan 2.1; sáng tác nhạc với ACE-Step 1.5. Thư viện cung cấp các giao diện lập trình tương đồng với PyTorch (như `from_pretrained`, LoRA, schedulers, CPU offload) và có khả năng tải trực tiếp các định dạng tệp thông dụng từ Hugging Face Hub mà không cần bước chuyển đổi trung gian.

---

## Nguồn (1)
- [[2026-12-17_radar_Introducing_Diffusersjs_local_|Introducing Diffusers.js: local image, video and music generation in your browser]] · [link](https://huggingface.co/blog/diffusersjs) · 📅 Tue, 15 Dec 2026 00:00:00 GMT

## Liên quan
- [[Radar — Tối ưu hóa suy luận mô hình Diffusion trên GPU RTX]]