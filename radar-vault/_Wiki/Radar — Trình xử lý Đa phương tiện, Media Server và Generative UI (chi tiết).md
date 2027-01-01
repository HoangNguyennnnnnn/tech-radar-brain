---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-01'
---

# Trình xử lý Đa phương tiện, Media Server và Generative UI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình xử lý Đa phương tiện, Media Server và Generative UI]] · 6 nguồn · 🗓 2026-10-24

## Tổng hợp đầy đủ

- **Biên tập và Khôi phục Media**: LosslessCut đóng vai trò là giao diện GUI cho [[Radar — Công cụ Chỉnh sửa Video-Audio Lossless|FFmpeg]] giúp cắt, hợp nhất video/audio cực nhanh mà không cần mã hóa lại. Jasna là công cụ phục hồi vùng mosaic trên video/ảnh chạy trên GPU NVIDIA/AMD sử dụng mô hình BasicVSR++ và LTX. HeliosGen là ứng dụng desktop dựng đường ống (pipeline) sinh ảnh/video AI theo dạng node trên canvas vô tận.
- **Media Streaming**: LibreTV chuyển sang Next.js 15, cho phép tìm kiếm phim từ nhiều nguồn, tích hợp trình phát ArtPlayer + hls.js và quản lý danh sách IPTV (M3U/EPG). PlxNative là ứng dụng Plex độc lập cho TV LG webOS viết bằng Rust/C++, vẽ trực tiếp lên GPU ở tốc độ 60 fps và phát video qua bộ giải mã phần cứng mà không dùng Chromium.
- **Trích xuất văn bản**: Umi-OCR là phần mềm OCR mã nguồn mở, chạy offline trên Windows/Linux, hỗ trợ chụp màn hình, nhận diện [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] quét, mã QR và xử lý công thức [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|toán học]].

---

## Nguồn (6)
- [[2026-10-22_radar_mifilossless-cut|mifi/lossless-cut]] · [link](https://github.com/mifi/lossless-cut)
- [[2026-10-20_radar_Kruk2jasna|Kruk2/jasna]] · [link](https://github.com/Kruk2/jasna)
- [[2026-10-17_radar_SegFault42HeliosGen|SegFault42/HeliosGen]] · [link](https://github.com/SegFault42/HeliosGen)
- [[2026-10-17_radar_LibreSparkLibreTV|LibreSpark/LibreTV]] · [link](https://github.com/LibreSpark/LibreTV)
- [[2026-10-12_radar_GLinnik21plx-native|GLinnik21/plx-native]] · [link](https://github.com/GLinnik21/plx-native)
- [[2026-10-11_radar_hiroi-soraUmi-OCR|hiroi-sora/Umi-OCR]] · [link](https://github.com/hiroi-sora/Umi-OCR)

## Liên quan
- [[Radar — Công cụ Chỉnh sửa Video-Audio Lossless]]