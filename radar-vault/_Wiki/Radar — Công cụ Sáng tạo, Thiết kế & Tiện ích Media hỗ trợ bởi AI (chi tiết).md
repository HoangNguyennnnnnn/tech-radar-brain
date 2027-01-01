---
source_count: 13
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-01'
---

# Công cụ Sáng tạo, Thiết kế & Tiện ích Media hỗ trợ bởi AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Sáng tạo, Thiết kế & Tiện ích Media hỗ trợ bởi AI]] · 13 nguồn · 🗓 2026-09-12

## Tổng hợp đầy đủ

- **Sản xuất Video & Game**:
  - `Open-Sora 2.0` (mô hình 11B) đạt hiệu suất tương đương với HunyuanVideo 11B và Step-Video 30B trên các bảng xếp hạng VBench và Human Preference, hỗ trợ mã nguồn và checkpoint mở hoàn toàn với chi phí huấn luyện tối ưu ($200K).
  - `GameFactory-3A` chuyển đổi yêu cầu trò chơi thành tài nguyên (hình ảnh, 3D, chuyển động, âm thanh, video CG) và mã nguồn sẵn sàng cho các engine phổ biến (UE5, Unity, Godot, Blender, three.js).
- **Âm thanh & Giọng nói**:
  - `voicebox` là phòng thu giọng nói AI local-first (thay thế ElevenLabs và WisprFlow), hỗ trợ nhân bản giọng nói từ vài giây âm thanh mẫu, tích hợp 7 TTS engine (như Qwen3-TTS, Kokoro) và hỗ trợ 23 ngôn ngữ.
- **Thiết kế & Đồ họa**:
  - `logocreator` sử dụng FLUX.2 pro trên Together AI để tạo logo thương hiệu và xuất bộ nhận diện miễn phí.
  - `diagram-design` cung cấp 38 loại sơ đồ biên tập (HTML + SVG) tự chứa, không dùng Mermaid, tối ưu cho Claude Code, Codex và Pi.
  - `vtracer` là công cụ chuyển đổi ảnh raster (JPG, PNG) sang vector (SVG) viết bằng Rust, sử dụng thuật toán xử lý tuyến tính nhanh chóng và tiết kiệm dung lượng hơn so với Potrace hay Adobe Illustrator.
  - `armorpaint` là phần mềm vẽ texture 3D PBR mã nguồn mở dành cho nhà phát triển.
- **Dịch thuật & Giải trí**:
  - `koharu` là công cụ dịch manga tự động viết bằng Rust, chạy cục bộ các mô hình phát hiện vật thể, OCR, inpainting và LLM để dịch và tái tạo bong bóng thoại.
  - `arnis` cho phép tạo thế giới Minecraft chi tiết từ dữ liệu địa lý thực tế của OpenStreetMap.
  - `douyin-downloader` (V2.0) hỗ trợ tải hàng loạt video, hình ảnh, bộ sưu tập từ Douyin, TikTok và YouTube kèm giao diện desktop Douzy.
  - `MusicFree` là trình phát nhạc miễn phí, không quảng cáo, hoạt động dựa trên cơ chế plugin nguồn nhạc cho Android, HarmonyOS và Desktop.
  - `remux` là máy chủ media tự lưu trữ tương thích với API Jellyfin, hỗ trợ stream trực tiếp từ torrent, WebDAV và Stremio add-ons.
  - `ultralytics` tiếp tục cập nhật các mô hình thị giác máy tính SOTA YOLO (YOLO26, YOLO11, YOLOv8) cho các tác vụ phát hiện vật thể, phân vùng và bám vết.

## Nguồn (13)
- [[2026-09-12_radar_ultralyticsultralytics|ultralytics/ultralytics]] · [link](https://github.com/ultralytics/ultralytics)
- [[2026-09-12_radar_jiji262douyin-downloader|jiji262/douyin-downloader]] · [link](https://github.com/jiji262/douyin-downloader)
- [[2026-09-12_radar_armory3darmorpaint|armory3d/armorpaint]] · [link](https://github.com/armory3d/armorpaint)
- [[2026-09-12_radar_cathrynlaverydiagram-design|cathrynlavery/diagram-design]] · [link](https://github.com/cathrynlavery/diagram-design)
- [[2026-09-11_radar_jamiepinevoicebox|jamiepine/voicebox]] · [link](https://github.com/jamiepine/voicebox)
- [[2026-09-11_radar_OpenDCAIGameFactory-3A|OpenDCAI/GameFactory-3A]] · [link](https://github.com/OpenDCAI/GameFactory-3A)
- [[2026-09-10_radar_maotoumaoMusicFree|maotoumao/MusicFree]] · [link](https://github.com/maotoumao/MusicFree)
- [[2026-09-10_radar_hpcaitechOpen-Sora|hpcaitech/Open-Sora]] · [link](https://github.com/hpcaitech/Open-Sora)
- [[2026-09-10_radar_lostb1tremux|lostb1t/remux]] · [link](https://github.com/lostb1t/remux)
- [[2026-09-09_radar_visioncortexvtracer|visioncortex/vtracer]] · [link](https://github.com/visioncortex/vtracer)
- [[2026-09-09_radar_koharu-rskoharu|koharu-rs/koharu]] · [link](https://github.com/koharu-rs/koharu)
- [[2026-09-09_radar_louis-earnis|louis-e/arnis]] · [link](https://github.com/louis-e/arnis)
- [[2026-09-09_radar_Nutlopelogocreator|Nutlope/logocreator]] · [link](https://github.com/Nutlope/logocreator)

## Liên quan
- [[Radar — Công cụ và Nền tảng AI Chuyên biệt]]