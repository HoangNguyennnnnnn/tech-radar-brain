---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-11'
status: draft
source_count: 4
---

# Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming)]] · 4 nguồn · 🗓 2026-10-05

## Tổng hợp đầy đủ

- **benilla**: Client game World of Warcraft 1.12.1 hoàn chỉnh được viết mới hoàn toàn bằng Rust và Bevy. Dự án tự xây dựng lại toàn bộ định dạng tệp (MPQ, BLP, DBC, ADT, v.v.), giao thức mạng và công cụ giao diện mà không sử dụng bất kỳ mã nguồn gốc hay tài nguyên đóng gói sẵn nào của Blizzard.
- **touchHLE**: Trình giả lập mức cao (HLE) cho các ứng dụng iOS đời đầu. Thay vì mô phỏng phần cứng iPhone/iPod touch, touchHLE tự thay thế iOS và cung cấp các triển khai riêng cho các framework hệ thống (UIKit, Foundation, OpenGL ES, v.v.), tập trung chủ yếu vào các tựa game thời kỳ iPhone OS 2.x, 3.x và iOS 4.0.x.
- **Madeira**: Dự án nghiên cứu kết hợp Wine (ARM64EC), FEX-Emu (dịch x86-64 sang ARM64) và DXMT (dịch D3D11 sang Metal) để chạy các trò chơi PC Windows trên iPhone chưa jailbreak dưới dạng một tiến trình Mach duy nhất. Yêu cầu JIT (kết nối bộ gỡ lỗi như StikDebug) và tài khoản Apple ID để ký ứng dụng hàng tuần.
- **Exodium**: Trình khởi chạy game cổ điển đa nền tảng (Linux, macOS, Windows) dựa trên dự án bảo tồn eXoDOS (hơn 9.000 trò chơi DOS). Exodium thay thế giao diện LaunchBox (chỉ hỗ trợ Windows) bằng một ứng dụng native nhỏ gọn, hỗ trợ tải trực tuyến các trò chơi từ torrent của eXoDOS và khởi chạy qua trình giả lập được cấu hình sẵn.

## Nguồn (4)
- [[2026-10-05_radar_samwhosungbenilla|samwhosung/benilla]] · [link](https://github.com/samwhosung/benilla)
- [[2026-10-04_radar_touchHLEtouchHLE|touchHLE/touchHLE]] · [link](https://github.com/touchHLE/touchHLE)
- [[2026-09-29_radar_tvollstaedtexodium|tvollstaedt/exodium]] · [link](https://github.com/tvollstaedt/exodium)
- [[2026-09-29_radar_willfaustMadeira|willfaust/Madeira]] · [link](https://github.com/willfaust/Madeira)

## Liên quan
- [[Radar — Giả lập Phần cứng, Đồ họa và Kỹ thuật Ngược]]
- [[Radar — Giả lập, Trò chơi & Đa phương tiện]]