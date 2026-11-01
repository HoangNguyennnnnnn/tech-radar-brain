---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-07
---

# Công nghệ Đa phương tiện, Thị giác máy tính và Tạo nội dung AI (Multimedia — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Đa phương tiện, Thị giác máy tính và Tạo nội dung AI (Multimedia]] · 7 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **ComfyUI**: Công cụ tạo nội dung AI dạng đồ thị nút hỗ trợ các mô hình mã nguồn mở mới nhất và các API mô hình đóng (như Nano Banana, Seedance). Dự án cũng cung cấp kho lưu trữ `workflow_templates` chứa các mẫu quy trình làm việc chính thức và các bản thiết kế đồ thị con (subgraph blueprints) hiển thị trên trang web Astro tĩnh.
- **NVIDIA NeMo Speech**: Khung AI tạo sinh quy mô lớn cho các nhà nghiên cứu giọng nói. Các cập nhật năm 2026 bao gồm: MagpieTTS v2607 hỗ trợ 12 ngôn ngữ (bao gồm tiếng Việt - Vi); Nemotron-3.5-ASR-Streaming-0.6B hỗ trợ 40 ngôn ngữ với độ trễ kiểm soát từ 80ms-1s; và Nemotron 3 VoiceChat hỗ trợ hội thoại song công, tự nhiên và có thể ngắt lời với độ trễ thấp.
- **SuperSplat**: Trình chỉnh sửa 3D Gaussian Splat được xây dựng trên công nghệ web (PlayCanvas), chạy trực tiếp trong trình duyệt mà không cần cài đặt, cho phép kiểm tra, chỉnh sửa, tối ưu hóa và xuất bản các tệp splat.
- **Supervision**: Thư viện Python (yêu cầu Python >= 3.10) độc lập với mô hình, cung cấp các kết nối cho các thư viện phổ biến như Ultralytics, Transformers, MMDetection để vẽ khung nhận diện (annotators), quản lý tập dữ liệu và đếm vùng thời gian thực.
- **Video-use**: Công cụ biên tập video mã nguồn mở hoạt động thông qua Claude Code. Nó tự động cắt bỏ các từ thừa (umm, uh), tự động chỉnh màu qua [[Radar — Công cụ Chỉnh sửa Video-Audio Lossless|ffmpeg]], tạo hiệu ứng chuyển âm mượt mà (30ms audio fade), chèn phụ đề phong cách tùy chỉnh và tạo các lớp phủ hoạt ảnh song song qua các sub-agent.
- **Antra**: Trình xây dựng thư viện nhạc desktop một tệp nhị phân duy nhất (không cần cài đặt Python). Antra chuyển đổi các liên kết từ Spotify, YouTube Music, Apple Music, Tidal, Qobuz, Deezer thành các tệp nhạc cục bộ (FLAC, ALAC, AAC, MP3) được gắn đầy đủ siêu dữ liệu (metadata, ảnh bìa, lời bài hát) và sắp xếp theo cấu trúc thư mục Artist/Album tương thích với các máy chủ phương tiện như Jellyfin hay Plex.

## Nguồn (7)
- [[2026-08-07_radar_playcanvassupersplat|playcanvas/supersplat]] · [link](https://github.com/playcanvas/supersplat)
- [[2026-08-06_radar_roboflowsupervision|roboflow/supervision]] · [link](https://github.com/roboflow/supervision)
- [[2026-08-06_radar_anandprtpAntra|anandprtp/Antra]] · [link](https://github.com/anandprtp/Antra)
- [[2026-08-06_radar_browser-usevideo-use|browser-use/video-use]] · [link](https://github.com/browser-use/video-use)
- [[2026-08-06_radar_NVIDIA-NeMoSpeech|NVIDIA-NeMo/Speech]] · [link](https://github.com/NVIDIA-NeMo/Speech)
- [[2026-08-06_radar_Comfy-Orgworkflow_templates|Comfy-Org/workflow_templates]] · [link](https://github.com/Comfy-Org/workflow_templates)
- [[2026-08-06_radar_Comfy-OrgComfyUI|Comfy-Org/ComfyUI]] · [link](https://github.com/Comfy-Org/ComfyUI)