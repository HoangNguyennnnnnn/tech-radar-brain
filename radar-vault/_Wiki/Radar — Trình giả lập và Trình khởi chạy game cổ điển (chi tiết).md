---
type: note
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-05'
---

# Trình giả lập và Trình khởi chạy game cổ điển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trình giả lập và Trình khởi chạy game cổ điển]] · 4 nguồn · 🗓 2026-10-04

## Tổng hợp đầy đủ

Cộng đồng bảo tồn và chơi game cổ điển đang đón nhận nhiều công cụ giả lập và phát triển mới trên các nền tảng di động và máy tính. Dự án [[Radar — Trình giả lập và Trình khởi chạy game cổ điển|touchHLE]] sử dụng phương pháp giả lập mức cao (HLE) viết bằng Rust để thay thế hệ điều hành iOS bằng các triển khai khung hệ thống tự xây dựng (Foundation, UIKit, OpenGL ES...). Mục tiêu của touchHLE là chạy các trò chơi từ thời kỳ đầu của iPhone OS 2.x, 3.x và iOS 4.0.x trên các hệ điều hành máy tính hiện đại và Android mà không cần mô phỏng trực tiếp phần cứng thiết bị.

Trên chiều ngược lại, Madeira mang đến khả năng chạy các trò chơi PC Windows (kiến trúc x86-64) trực tiếp trên các thiết bị iOS chưa jailbreak (jailed iOS). Ứng dụng này hoạt động như một tiến trình Mach duy nhất trên iOS, kết hợp Wine (ARM64EC), FEX-Emu để dịch lệnh x86-64 sang ARM64, và thư viện DXMT để chuyển đổi tập lệnh đồ họa D3D11 sang Metal. Do yêu cầu quyền JIT (cần trình gỡ lỗi đính kèm như StikDebug), Madeira hiện được phân phối qua hình thức sideloading thay vì App Store.

Đối với game PC cổ điển, Exodium đóng vai trò là một client giao diện bản địa (frontend) đa nền tảng cho bộ sưu tập eXoDOS nổi tiếng. Thay vì bắt buộc người dùng tải toàn bộ gói dữ liệu khổng lồ 500 GB, Exodium cho phép duyệt danh mục, tải trực tiếp từng tựa game DOS hoặc Windows 3.x/9x thông qua giao thức torrent và khởi chạy chúng trong các trình giả lập được cấu hình sẵn. Ngoài ra, đối với những người muốn tự tạo game cổ điển, Pyxel cung cấp một engine lập trình game retro bằng Python với các giới hạn phần cứng mô phỏng (chỉ hỗ trợ bảng màu 16 màu và 4 kênh âm thanh) giúp đơn giản hóa việc thiết kế game pixel-art.

## Nguồn (4)
- [[2026-10-04_radar_touchHLEtouchHLE|touchHLE/touchHLE]] · [link](https://github.com/touchHLE/touchHLE)
- [[2026-09-29_radar_tvollstaedtexodium|tvollstaedt/exodium]] · [link](https://github.com/tvollstaedt/exodium)
- [[2026-09-29_radar_willfaustMadeira|willfaust/Madeira]] · [link](https://github.com/willfaust/Madeira)
- [[2026-09-27_radar_kitaopyxel|kitao/pyxel]] · [link](https://github.com/kitao/pyxel)

## Liên quan
- [[Radar — Trình giả lập, Trình khởi chạy & Trò chơi (Emulators & Retro Gaming)]]