---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-09-18
---

# Giải pháp Vượt tường lửa và Bảo mật Mạng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giải pháp Vượt tường lửa và Bảo mật Mạng]] · 7 nguồn · 🗓 2026-09-18

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):

- **Quản lý Proxy quy mô lớn (PasarGuard)**: PasarGuard kết hợp Python và React.js để tạo ra một bảng điều khiển trực quan (giao diện Web UI) và REST API, cho phép quản lý tập trung hàng trăm tài khoản proxy nhằm chống kiểm duyệt. Công cụ hỗ trợ đầy đủ các giao thức hiện đại như Vmess, VLESS, Trojan, Shadowsocks, WireGuard, Hysteria2 cùng các công nghệ bảo mật TLS và REALITY, hỗ trợ cấu hình đa nút (multi-node) và giới hạn truy cập của người dùng.
- **Vượt chặn nâng cao bằng MASQUE (Aether)**: Aether là client vượt kiểm duyệt viết bằng Rust, được thiết kế đặc biệt cho các môi trường mạng bị kiểm duyệt gắt gao và hạn chế nghiêm ngặt, nơi thường xuyên áp dụng DPI, bóp băng thông UDP và chặn IP đầu cuối (endpoint). Aether tự động phát hiện các tuyến đường khả dụng, thiết lập đường hầm mã hóa MASQUE (HTTP/3 & HTTP/2) hoặc WireGuard lồng nhau (nested/gool) hoặc lồng MASQUE (mim) để thay đổi IP đầu ra, hỗ trợ ngụy trang lưu lượng, định tuyến theo tên miền TLS và tích hợp cả lối ra qua mạng Tor.
- **Tối ưu hóa lưu lượng và Nghiên cứu mạng**: 
  - Dự án **zapret-discord-youtube** sử dụng công cụ WinDivert để đánh chặn và lọc lưu lượng, giúp người dùng vượt qua các rào cản truy cập YouTube và Discord trên Windows.
  - **OpenFlux** cung cấp một giải pháp phi thương mại dưới dạng đường hầm TCP hỗ trợ đa nền tảng (bao gồm cả VPN hệ thống trên iOS và Android) phục vụ mục đích nghiên cứu cấu trúc mạng.
- **Hỗ trợ điều tra số (OSINT) và Tìm kiếm bảo mật**:
  - **Flowsint**: Nền tảng khám phá đồ thị OSINT mã nguồn mở dành cho các nhà điều tra và chuyên gia an ninh mạng, được thiết kế để phục vụ điều tra có đạo đức, minh bạch và có thể xác thực.
  - **SearXNG**: Công cụ tìm kiếm metasearch miễn phí, tổng hợp kết quả từ nhiều dịch vụ tìm kiếm và cơ sở dữ liệu khác nhau mà không theo dõi hoặc thu thập hồ sơ hành vi của người dùng.
  - **Sherlock**: Công cụ dòng lệnh phổ biến giúp tìm kiếm sự hiện diện của một hoặc nhiều tên người dùng (username) trên hơn 400 mạng lưới xã hội khác nhau, hỗ trợ xuất kết quả ra các định dạng CSV, XLSX hoặc TXT.

## Nguồn (7)
- [[2026-09-16_radar_searxngsearxng|searxng/searxng]] · [link](https://github.com/searxng/searxng)
- [[2026-09-16_radar_reconurgeflowsint|reconurge/flowsint]] · [link](https://github.com/reconurge/flowsint)
- [[2026-09-16_radar_PasarGuardpanel|PasarGuard/panel]] · [link](https://github.com/PasarGuard/panel)
- [[2026-09-16_radar_CluvexStudioAether|CluvexStudio/Aether]] · [link](https://github.com/CluvexStudio/Aether)
- [[2026-09-15_radar_sherlock-projectsherlock|sherlock-project/sherlock]] · [link](https://github.com/sherlock-project/sherlock)
- [[2026-09-14_radar_Flowsealzapret-discord-youtube|Flowseal/zapret-discord-youtube]] · [link](https://github.com/Flowseal/zapret-discord-youtube)
- [[2026-09-13_radar_p1neappleXpressOpenFlux|p1neappleXpress/OpenFlux]] · [link](https://github.com/p1neappleXpress/OpenFlux)