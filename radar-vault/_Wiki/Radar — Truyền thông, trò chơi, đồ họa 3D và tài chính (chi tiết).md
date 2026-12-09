---
source_count: 12
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-30'
---

# Truyền thông, trò chơi, đồ họa 3D và tài chính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Truyền thông, trò chơi, đồ họa 3D và tài chính]] · 12 nguồn · 🗓 2026-09-29

## Tổng hợp đầy đủ

- **[[Radar — Các nghiên cứu và đột phá kỹ thuật mới (AI, Đồ họa, Hệ thống)|Đồ họa]] 3D và giả lập trò chơi**:
  - **Spirula Studio** là trình huấn luyện 3D Gaussian Splatting (3DGS) độc lập, viết dưới dạng một tệp thực thi duy nhất không phụ thuộc vào Python, PyTorch hay COLMAP. Công cụ chạy trên các GPU [[NVIDIA]], AMD, Intel và Apple thông qua Vulkan Compute, cho phép huấn luyện 10 triệu Gaussian đầy đủ SH trong 8 GB VRAM và hỗ trợ xuất ngược ra lưới 3D có vân bề mặt (textured mesh).
  - **Madeira** kết hợp Wine (ARM64EC), FEX-Emu (dịch lệnh từ x86-64 sang ARM64) và DXMT (dịch D3D11 sang Metal) thành một tiến trình Mach duy nhất trên iOS để chạy các game PC Windows. Dự án yêu cầu JIT (sử dụng StikDebug) và hiện đã chơi được các tựa game như Thumper và ULTRAKILL trên iPhone 13 Pro (A15).
  - **Exodium** là trình khởi chạy game retro đa nền tảng (Windows, macOS, Linux) cho bộ sưu tập eXoDOS. Thay vì bắt buộc tải toàn bộ tệp torrent dung lượng 500 GB như LaunchBox, Exodium cho phép người dùng duyệt danh mục và tải trực tuyến từng tựa game riêng lẻ để chạy trên các trình giả lập được cấu hình sẵn.
  - **Pyxel** là một retro game engine dành cho Python, giới hạn hiển thị ở 16 màu và hỗ trợ tối đa 4 kênh âm thanh đồng thời, giúp đơn giản hóa việc phát triển các trò chơi phong cách pixel-art cổ điển.
- **Ứng dụng truyền thông và giải trí**:
  - **PipePipe** là bản fork độc lập từ dự án NewPipe dành cho Android từ đầu năm 2022. Ứng dụng tích hợp SponsorBlock để bỏ qua quảng cáo, khôi phục lượt dislike bằng ReturnYouTubeDislike, hỗ trợ bộ giải mã AV1/VP9, hiển thị bình luận trực tiếp dạng danmaku và cho phép tải xuống toàn bộ danh sách phát.
  - **MovieBox-TUI** cung cấp giao diện dòng lệnh (TUI) hỗ trợ đầy đủ bàn phím và chuột để tìm kiếm, tải xuống và phát trực tuyến phim, phim truyền hình, anime thông qua các trình phát video cục bộ. Công cụ hỗ trợ tải xuống đa phân đoạn đồng thời, tự động đồng bộ phụ đề và hiển thị ảnh bìa trực tiếp trên terminal.
  - **Vega-App** là ứng dụng phát trực tuyến đa phương tiện không quảng cáo dành cho Android, hỗ trợ nhiều đường tiếng, phụ đề ngoài, đồng bộ hóa với ứng dụng máy tính (Vega for Desktop) và cho phép người dùng tự tạo nguồn cấp nội dung (provider sources).
  - **FxEmbed** là một Cloudflare Worker giúp sửa lỗi hiển thị liên kết (embeds) của mạng xã hội X (Twitter) và Bluesky trên các nền tảng như Discord và Telegram bằng cách chuyển đổi liên kết sang định dạng tương thích.
- **Công cụ hỗ trợ chơi game và tài chính**:
  - **DmNote** là ứng dụng hiển thị phím bấm (key viewer) tùy biến dành cho game DJMAX RESPECT V và các trò chơi khác trên Windows và macOS. Ứng dụng được xây dựng bằng React 19, TypeScript và Tauri, hỗ trợ hiển thị KPS (Keys Per Second), tùy biến CSS và có chế độ OBS chuyên dụng để giảm tải cho khung hình của game.
  - **cs2-dumper** là công cụ kết xuất (dumper) các offset và interface bên ngoài cho tựa game Counter-Strike 2 trên Windows và Linux, hoạt động dựa trên thư viện đọc bộ nhớ memflow.
  - **PanWatch (Đình Bản Hiệp)** là trợ lý tự lưu trữ bằng Docker để giám sát thị trường chứng khoán A-share, HK và US. Công cụ tích hợp khung quyết định đầu tư đa tác nhân **TradingAgents** (gồm 4 nhóm phân tích: kỹ thuật, tâm lý, tin tức, cơ bản; kết hợp tranh luận mua/bán, kiểm soát rủi ro và PM ra quyết định) để gửi báo cáo phân tích sâu đến Telegram, WeChat, DingTalk trong vòng 3-5 phút với chi phí ước tính khoảng $0.05 mỗi lần chạy qua API DeepSeek.

## Nguồn (12)
- [[2026-09-29_radar_tvollstaedtexodium|tvollstaedt/exodium]] · [link](https://github.com/tvollstaedt/exodium)
- [[2026-09-29_radar_willfaustMadeira|willfaust/Madeira]] · [link](https://github.com/willfaust/Madeira)
- [[2026-09-29_radar_InfinityLoop1308PipePipe|InfinityLoop1308/PipePipe]] · [link](https://github.com/InfinityLoop1308/PipePipe)
- [[2026-09-27_radar_vega-orgvega-app|vega-org/vega-app]] · [link](https://github.com/vega-org/vega-app)
- [[2026-09-27_radar_kitaopyxel|kitao/pyxel]] · [link](https://github.com/kitao/pyxel)
- [[2026-09-27_radar_Alban1911Rose|Alban1911/Rose]] · [link](https://github.com/Alban1911/Rose)
- [[2026-09-26_radar_a2xcs2-dumper|a2x/cs2-dumper]] · [link](https://github.com/a2x/cs2-dumper)
- [[2026-09-26_radar_FxEmbedFxEmbed|FxEmbed/FxEmbed]] · [link](https://github.com/FxEmbed/FxEmbed)
- [[2026-09-25_radar_mesamirhMovieBox-Tui|mesamirh/MovieBox-Tui]] · [link](https://github.com/mesamirh/MovieBox-Tui)
- [[2026-09-25_radar_harry7557558spirula-studio|harry7557558/spirula-studio]] · [link](https://github.com/harry7557558/spirula-studio)
- [[2026-09-25_radar_DmNote-AppDmNote|DmNote-App/DmNote]] · [link](https://github.com/DmNote-App/DmNote)
- [[2026-09-24_radar_TNT-LikelyPanWatch|TNT-Likely/PanWatch]] · [link](https://github.com/TNT-Likely/PanWatch)

## Liên quan
- [[Radar — Công nghệ Game, Giả lập và Đồ họa 3D]]