---
source_count: 15
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-04'
---

# Ứng dụng tiện ích và công cụ cục bộ cho người dùng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng tiện ích và công cụ cục bộ cho người dùng]] · 15 nguồn · 🗓 2026-09-03

## Tổng hợp đầy đủ

- **Đọc sách và giải trí**: `Readest` (30) là trình đọc sách điện tử mã nguồn mở hiện đại được viết lại từ Foliate, sử dụng Next.js 16 và Tauri v2. Hỗ trợ đa nền tảng (macOS, Windows, Linux, Android, iOS, Web) và nhiều định dạng (EPUB, PDF, MOBI, Markdown, v.v.), tích hợp chế độ đọc song song chia đôi màn hình và tra cứu từ điển (Yomitan). `RomM` (35) là trình quản lý và chơi game giả lập tự lưu trữ (self-hosted). Tự động làm phong phú thư viện game bằng siêu dữ liệu từ IGDB, Screenscraper, MobyGames và ảnh nghệ thuật từ SteamGridDB. Hỗ trợ chơi game trực tiếp trên trình duyệt qua EmulatorJS và `Ruffle` (32) - trình giả lập Adobe Flash Player viết bằng Rust.
- **Tiện ích văn phòng và hệ thống**:
  - `Handy` (48): Ứng dụng chuyển giọng nói thành văn bản (STT) ngoại tuyến, đa nền tảng sử dụng mô hình Whisper cục bộ để bảo vệ quyền riêng tư. Người dùng nhấn phím tắt để ghi âm và văn bản sẽ được dán trực tiếp vào trường nhập liệu hiện tại.
  - `Harper` (55): Công cụ kiểm tra ngữ pháp tiếng Anh ngoại tuyến viết bằng Rust. Tốc độ xử lý tính bằng mili-giây, tiêu thụ bộ nhớ chỉ bằng 1/50 so với LanguageTool và có thể chạy qua WebAssembly để đảm bảo tính riêng tư tuyệt đối.
  - `Windhawk` (60): Nền tảng tùy biến các chương trình Windows thông qua cơ chế global injection và hooking, cho phép cài đặt và phát triển các bản mod hệ thống một cách dễ dàng.
  - `Clash-verge-rev` (45): Trình khách GUI hiện đại dựa trên Tauri cho Clash Meta (mihomo), hỗ trợ Windows, macOS và Linux với các tính năng như chế độ TUN, sao lưu WebDav và chỉnh sửa quy trình trực quan.
  - `Mindwtr` (4): Ứng dụng quản lý công việc (to-do) cục bộ ([[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|local-first]]) miễn phí, mã nguồn mở dựa trên phương pháp Getting Things Done (GTD), hỗ trợ máy tính và di động, tích hợp máy chủ MCP.
  - `Robin` (18): Công cụ OSINT (tình báo nguồn mở) mạng tối (Dark Web) hỗ trợ bởi AI. Sử dụng LLM để tinh lọc truy vấn, lọc kết quả tìm kiếm từ các công cụ tìm kiếm mạng tối và tóm tắt cuộc điều tra.
  - `Checkstyle` (46): Công cụ kiểm tra chất lượng mã nguồn Java nhằm đảm bảo tuân thủ các tiêu chuẩn viết mã (như Google Java Style Guide).
  - `ipatool` (49): Công cụ dòng lệnh hỗ trợ tìm kiếm và tải xuống các gói ứng dụng iOS/iPadOS/tvOS/visionOS (tệp .ipa) trực tiếp từ App Store thông qua Apple ID.
  - `Airgorah` (51): Phần mềm kiểm thử bảo mật WiFi trên Linux dựa trên bộ công cụ aircrack-ng, viết bằng Rust và sử dụng giao diện GTK4.
  - `fish-shell` (52): Trình vỏ dòng lệnh (command line shell) thân thiện với người dùng cho macOS và Linux, tích hợp sẵn tô sáng cú pháp và tự động gợi ý khi gõ.
  - `librespot` (41): Thư viện khách mã nguồn mở cho Spotify viết bằng Rust, hoạt động như một bộ thu Spotify Connect (yêu cầu tài khoản Premium).
  - `tchMaterial-parser` (42): Công cụ tải xuống sách giáo khoa điện tử PDF từ Nền tảng Giáo dục Thông minh Tiểu học và Trung học Quốc gia Trung Quốc, hỗ trợ tự động đặt tên và thêm dấu trang.

## Nguồn (15)
- [[2026-09-03_radar_dongdongbhMindwtr|dongdongbh/Mindwtr]] · [link](https://github.com/dongdongbh/Mindwtr)
- [[2026-09-03_radar_apurvsinghgautamrobin|apurvsinghgautam/robin]] · [link](https://github.com/apurvsinghgautam/robin)
- [[2026-09-01_radar_readestreadest|readest/readest]] · [link](https://github.com/readest/readest)
- [[2026-09-01_radar_ruffle-rsruffle|ruffle-rs/ruffle]] · [link](https://github.com/ruffle-rs/ruffle)
- [[2026-09-01_radar_rommappromm|rommapp/romm]] · [link](https://github.com/rommapp/romm)
- [[2026-09-01_radar_librespot-orglibrespot|librespot-org/librespot]] · [link](https://github.com/librespot-org/librespot)
- [[2026-09-01_radar_happycola233tchMaterial-parser|happycola233/tchMaterial-parser]] · [link](https://github.com/happycola233/tchMaterial-parser)
- [[2026-09-01_radar_iptv-orgiptv|iptv-org/iptv]] · [link](https://github.com/iptv-org/iptv)
- [[2026-09-01_radar_clash-verge-revclash-verge-rev|clash-verge-rev/clash-verge-rev]] · [link](https://github.com/clash-verge-rev/clash-verge-rev)
- [[2026-09-01_radar_checkstylecheckstyle|checkstyle/checkstyle]] · [link](https://github.com/checkstyle/checkstyle)
- [[2026-09-01_radar_cjpaisHandy|cjpais/Handy]] · [link](https://github.com/cjpais/Handy)
- [[2026-09-01_radar_majdipatool|majd/ipatool]] · [link](https://github.com/majd/ipatool)
- [[2026-09-01_radar_martin-olivierairgorah|martin-olivier/airgorah]] · [link](https://github.com/martin-olivier/airgorah)
- [[2026-09-01_radar_fish-shellfish-shell|fish-shell/fish-shell]] · [link](https://github.com/fish-shell/fish-shell)
- [[2026-09-01_radar_Automatticharper|Automattic/harper]] · [link](https://github.com/Automattic/harper)

## Liên quan
- [[Radar — Ứng dụng Năng suất, Giáo dục và Đọc sách]]