---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-20'
---

# Ứng dụng máy tính và Công cụ tiện ích mã nguồn mở (Desktop Apps & Open-Source — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng máy tính và Công cụ tiện ích mã nguồn mở (Desktop Apps & Open-Source]] · 15 nguồn · 🗓 2026-09-07

## Tổng hợp đầy đủ

- **Xử lý âm thanh và giọng nói**:
  - **[[Radar — Ứng dụng máy tính và Công cụ tiện ích mã nguồn mở (Desktop Apps & Open-Source|Vibe]]** (bài 4) là ứng dụng gỡ băng (transcribe) âm thanh/video ngoại tuyến hoàn toàn trên thiết bị, hỗ trợ nhiều ngôn ngữ, tích hợp các mô hình Whisper, Nemotron 3.5, Parakeet TDT v3, hỗ trợ phân tách người nói (speaker diarization) và phân tích cục bộ qua Ollama.
  - **OmniVoice** (bài 15) là mô hình TTS zero-shot [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] hỗ trợ hơn 600 ngôn ngữ, cho phép nhân bản giọng nói chất lượng cao, thiết kế giọng nói qua thuộc tính (giới tính, tuổi, tông giọng) và đạt tốc độ suy luận cực nhanh (RTF ~0.025).
  - **MicYou** (bài 51) chuyển đổi thiết bị Android thành micro chất lượng cao cho máy tính qua Wi-Fi, USB hoặc Web, tích hợp bộ lọc nhiễu bằng AI và truyền âm thanh qua VB-CABLE (Windows), PipeWire (Linux) hoặc BlackHole (macOS).
- **Tiện ích hệ thống và Phát triển**:
  - **Portless** (bài 54) giải quyết phiền toái về số cổng (port) trong phát triển local bằng cách thay thế chúng bằng các URL `.localhost` cố định (ví dụ: `https://myapp.localhost`), tự động cấu hình cổng cho các framework phổ biến.
  - **Espanso** (bài 49) là trình mở rộng văn bản (text expander) viết bằng Rust, hoạt động hoàn toàn cục bộ, bảo mật cao, hỗ trợ phím tắt hệ thống, emoji, script tùy chỉnh và cấu hình bằng file YAML.
  - **Agent-browser** (bài 56) cung cấp CLI tự động hóa trình duyệt viết bằng Rust, được thiết kế riêng cho các [[AI Agent]] tương tác với web.
  - **Impactor** (bài 10) là ứng dụng sideload ứng dụng iOS/iPadOS/tvOS đa nền tảng mã nguồn mở, hỗ trợ ký ứng dụng bằng Apple ID và tích hợp SideStore/LiveContainer.
  - **RenoDX** (bài 34) cung cấp bộ công cụ mod game DirectX, cho phép thay thế shader, chèn buffer và nâng cấp swapchain thông qua hệ thống add-on của Reshade.
- **Quay màn hình, Đồ họa và Giải trí**:
  - **Cap** (bài 52) là giải pháp thay thế mã nguồn mở cho Loom, hỗ trợ quay màn hình/camera tốc độ cao, chỉnh sửa cục bộ, chia sẻ liên kết tức thì và cho phép tự lưu trữ dữ liệu trên bộ nhớ S3 riêng.
  - **Modly** (bài 60) là ứng dụng desktop (Windows, Linux, macOS Apple Silicon) giúp tạo lưới mô hình 3D từ ảnh hoặc prompt bằng các mô hình AI chạy trực tiếp trên GPU cục bộ của người dùng.
  - **Limusic** (bài 50) là trình phát YouTube Music mã nguồn mở cho desktop viết bằng Tauri + Rust + SvelteKit, phát nhạc không quảng cáo trực tiếp qua API nội bộ của YouTube và libmpv, hỗ trợ scrobble Last.fm và hiển thị trạng thái Discord.
- **Giám sát và Phân tích**:
  - **NetAlertX** (bài 41) là nền tảng giám sát thiết bị mạng và phát hiện tài sản liên tục dành cho homelab và đội ngũ IT, giúp phát hiện thiết bị lạ (shadow IT) và biến động IPAM.
  - **OpenReplay** (bài 43) là bộ công cụ ghi lại phiên truy cập (session replay) tự lưu trữ dành cho nhà phát triển, giúp tái hiện lỗi web bằng cách ghi lại hoạt động mạng, console log, lỗi JS và hiệu năng CPU/bộ nhớ.
  - **NoSignups** (bài 17) (trước đây là FckSignups) là danh sách tổng hợp các công cụ mã nguồn mở chạy trực tiếp trên trình duyệt mà không yêu cầu đăng ký tài khoản hay theo dõi người dùng.
  - **TypeWords** (bài 57) là công cụ mã nguồn mở giúp luyện gõ tiếng Anh và học từ vựng dựa trên đường cong trí nhớ, hỗ trợ thống kê lỗi sai và phát âm chuẩn.

---

## Nguồn (15)
- [[2026-09-07_radar_thewh1teaglevibe|thewh1teagle/vibe]] · [link](https://github.com/thewh1teagle/vibe)
- [[2026-09-07_radar_clarationImpactor|claration/Impactor]] · [link](https://github.com/claration/Impactor)
- [[2026-09-07_radar_k2-fsaOmniVoice|k2-fsa/OmniVoice]] · [link](https://github.com/k2-fsa/OmniVoice)
- [[2026-09-07_radar_BraveOPotatoFckSignups|BraveOPotato/FckSignups]] · [link](https://github.com/BraveOPotato/FckSignups)
- [[2026-09-06_radar_clshortfuserenodx|clshortfuse/renodx]] · [link](https://github.com/clshortfuse/renodx)
- [[2026-09-05_radar_netalertxNetAlertX|netalertx/NetAlertX]] · [link](https://github.com/netalertx/NetAlertX)
- [[2026-09-05_radar_openreplayopenreplay|openreplay/openreplay]] · [link](https://github.com/openreplay/openreplay)
- [[2026-09-05_radar_espansoespanso|espanso/espanso]] · [link](https://github.com/espanso/espanso)
- [[2026-09-05_radar_SimoHyperslimusic|SimoHypers/limusic]] · [link](https://github.com/SimoHypers/limusic)
- [[2026-09-05_radar_LanRhymeMicYou|LanRhyme/MicYou]] · [link](https://github.com/LanRhyme/MicYou)
- [[2026-09-05_radar_CapSoftwareCap|CapSoftware/Cap]] · [link](https://github.com/CapSoftware/Cap)
- [[2026-09-04_radar_vercel-labsportless|vercel-labs/portless]] · [link](https://github.com/vercel-labs/portless)
- [[2026-09-04_radar_vercel-labsagent-browser|vercel-labs/agent-browser]] · [link](https://github.com/vercel-labs/agent-browser)
- [[2026-09-04_radar_zyrononTypeWords|zyronon/TypeWords]] · [link](https://github.com/zyronon/TypeWords)
- [[2026-09-04_radar_lightningpixelmodly|lightningpixel/modly]] · [link](https://github.com/lightningpixel/modly)

## Liên quan
- [[Radar — Ứng dụng Tiện ích & Tự động hóa Mã nguồn mở]]
- [[Radar — Ứng dụng Tiện ích & Đa phương tiện cho Người dùng (Consumer Utilities & Media]]