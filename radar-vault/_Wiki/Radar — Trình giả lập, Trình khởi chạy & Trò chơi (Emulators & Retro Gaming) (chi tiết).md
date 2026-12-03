---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 5
---

# Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming)]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **benilla**: Client game World of Warcraft 1.12.1 hoàn chỉnh được viết mới hoàn toàn bằng Rust và Bevy. Dự án tự xây dựng lại toàn bộ định dạng tệp (MPQ, BLP, DBC, ADT, v.v.), giao thức mạng và công cụ giao diện mà không sử dụng bất kỳ mã nguồn gốc hay tài nguyên đóng gói sẵn nào của Blizzard.
- **touchHLE**: Trình giả lập mức cao (HLE) cho các ứng dụng iOS đời đầu. Thay vì mô phỏng phần cứng iPhone/iPod touch, touchHLE tự thay thế iOS và cung cấp các triển khai riêng cho các framework hệ thống (UIKit, Foundation, OpenGL ES, v.v.), tập trung chủ yếu vào các tựa game thời kỳ iPhone OS 2.x, 3.x và iOS 4.0.x.
- **Madeira**: Dự án nghiên cứu kết hợp Wine (ARM64EC), FEX-Emu (dịch x86-64 sang ARM64) và DXMT (dịch D3D11 sang Metal) để chạy các trò chơi PC Windows trên iPhone chưa jailbreak dưới dạng một tiến trình Mach duy nhất. Yêu cầu JIT (kết nối bộ gỡ lỗi như StikDebug) và tài khoản Apple ID để ký ứng dụng hàng tuần.
- **Exodium**: Trình khởi chạy game cổ điển đa nền tảng (Linux, macOS, Windows) dựa trên dự án bảo tồn eXoDOS (hơn 9.000 trò chơi DOS). Exodium thay thế giao diện LaunchBox (chỉ hỗ trợ Windows) bằng một ứng dụng native nhỏ gọn, hỗ trợ tải trực tuyến các trò chơi từ torrent của eXoDOS và khởi chạy qua trình giả lập được cấu hình sẵn.
Cộng đồng bảo tồn và chơi game cổ điển đang đón nhận nhiều công cụ giả lập và phát triển mới trên các nền tảng di động và máy tính. Dự án [[Radar — Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming)|touchHLE]] sử dụng phương pháp giả lập mức cao (HLE) viết bằng Rust để thay thế hệ điều hành iOS bằng các triển khai khung hệ thống tự xây dựng (Foundation, UIKit, OpenGL ES...). Mục tiêu của touchHLE là chạy các trò chơi từ thời kỳ đầu của iPhone OS 2.x, 3.x và iOS 4.0.x trên các hệ điều hành máy tính hiện đại và Android mà không cần mô phỏng trực tiếp phần cứng thiết bị.
Trên chiều ngược lại, Madeira mang đến khả năng chạy các trò chơi PC Windows (kiến trúc x86-64) trực tiếp trên các thiết bị iOS chưa jailbreak (jailed iOS). Ứng dụng này hoạt động như một tiến trình Mach duy nhất trên iOS, kết hợp Wine (ARM64EC), FEX-Emu để dịch lệnh x86-64 sang ARM64, và thư viện DXMT để chuyển đổi tập lệnh đồ họa D3D11 sang Metal. Do yêu cầu quyền JIT (cần trình gỡ lỗi đính kèm như StikDebug), Madeira hiện được phân phối qua hình thức sideloading thay vì App Store.
Đối với game PC cổ điển, Exodium đóng vai trò là một client giao diện bản địa (frontend) đa nền tảng cho bộ sưu tập eXoDOS nổi tiếng. Thay vì bắt buộc người dùng tải toàn bộ gói dữ liệu khổng lồ 500 GB, Exodium cho phép duyệt danh mục, tải trực tiếp từng tựa game DOS hoặc Windows 3.x/9x thông qua giao thức torrent và khởi chạy chúng trong các trình giả lập được cấu hình sẵn. Ngoài ra, đối với những người muốn tự tạo game cổ điển, Pyxel cung cấp một engine lập trình game retro bằng Python với các giới hạn phần cứng mô phỏng (chỉ hỗ trợ bảng màu 16 màu và 4 kênh âm thanh) giúp đơn giản hóa việc thiết kế game pixel-art.

## Nguồn (5)
- [[2026-10-05_radar_samwhosungbenilla|samwhosung/benilla]] · [link](https://github.com/samwhosung/benilla)
- [[2026-10-04_radar_touchHLEtouchHLE|touchHLE/touchHLE]] · [link](https://github.com/touchHLE/touchHLE)
- [[2026-09-29_radar_tvollstaedtexodium|tvollstaedt/exodium]] · [link](https://github.com/tvollstaedt/exodium)
- [[2026-09-29_radar_willfaustMadeira|willfaust/Madeira]] · [link](https://github.com/willfaust/Madeira)
- [[2026-09-27_radar_kitaopyxel|kitao/pyxel]] · [link](https://github.com/kitao/pyxel)
