---
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-08-22
---

# Công cụ Hệ thống và Tiện ích Mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Hệ thống và Tiện ích Mã nguồn mở]] · 14 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

- **Hệ thống quản lý phiên bản và Terminal**:
    - **Jujutsu (jj)**: VCS tương thích với Git nhưng lưu trữ bookmark (nhánh) và siêu dữ liệu cấp cao bên ngoài Git. Thiết kế trừu tượng hóa giao diện người dùng và thuật toán kiểm soát phiên bản khỏi hệ thống lưu trữ vật lý.
    - **Zellij**: Terminal multiplexer hướng tới sự đơn giản và mạnh mẽ, hỗ trợ cộng tác nhiều người chơi (multiplayer), giao diện chia bảng (floating/stacked panes) và hệ thống plugin WebAssembly.
- **Ảo hóa và Phần cứng**:
    - **Firecracker**: Công nghệ ảo hóa nguồn mở của AWS sử dụng KVM để tạo các microVM bảo mật, đa người dùng với overhead tối thiểu, phục vụ các dịch vụ serverless như AWS Lambda và AWS Fargate.
    - **OpenLogi**: Giải pháp thay thế gọn nhẹ, cục bộ cho Logitech Options+ viết bằng Rust (sử dụng GPUI), hỗ trợ remap nút, DPI, SmartShift qua HID++ trên cả Linux, macOS và Windows mà không cần tài khoản hay gửi telemetry.
- **Mạng và Giám sát**:
    - **RuView**: Nền tảng cảm biến WiFi chuyển đổi sóng vô tuyến thành trí tuệ không gian. Nó phát hiện sự hiện diện của người, đo nhịp thở/nhịp tim xuyên tường mà không cần camera hay thiết bị đeo. Tích hợp trực tiếp với Home Assistant, Apple Home, Google Home qua Matter hoặc MQTT.
    - **AdGuard Home**: Máy chủ DNS chặn quảng cáo và trình theo dõi trên toàn bộ mạng gia đình mà không cần cài đặt phần mềm client.
    - **Neko Master**: Dashboard hiện đại để trực quan hóa và phân tích lưu lượng mạng trong môi trường gateway cục bộ.
- **Các tiện ích khác**:
    - **Osmantic Deployment System (ODS)**: Giúp biến PC/Mac/Linux thành máy chủ AI cá nhân bằng cách tự động cài đặt và kết nối Ollama, Open WebUI, n8n, ComfyUI.
    - **NautilusTrader**: Động cơ giao dịch đa tài sản, đa sàn giao dịch viết bằng Rust với kiến trúc hướng sự kiện xác định (deterministic event-driven).
    - **[[Radar — Hạ tầng mạng, Ảo hóa và Công cụ tự lưu trữ|BookOrbit]]**: Nền tảng đọc sách và thư viện tự lưu trữ ([[Radar — Ứng dụng Tự lưu trữ và Hệ thống Cộng tác Thế hệ mới (Self-hosted Applications &|self-hosted]]) hỗ trợ đồng bộ 3 chiều giữa thiết bị Kobo, KOReader và trình duyệt web.
    - **Pumpkin**: Máy chủ Minecraft hiệu năng cao viết hoàn toàn bằng Rust, hỗ trợ đa luồng và tương thích với các phiên bản Java & Bedrock mới nhất.
    - **Protobuf**: Định dạng trao đổi dữ liệu tuần tự hóa của Google.
    - **Ghost**: Nền tảng xuất bản độc lập cho thành viên, đăng ký và bản tin.
    - **Libros Programación Gratis**: Thư viện sách lập trình miễn phí bằng tiếng Tây Ban Nha.

## Nguồn (14)
- [[2026-08-22_radar_midudevlibros-programacion-gra|midudev/libros-programacion-gratis]] · [link](https://github.com/midudev/libros-programacion-gratis)
- [[2026-08-22_radar_zellij-orgzellij|zellij-org/zellij]] · [link](https://github.com/zellij-org/zellij)
- [[2026-08-22_radar_jj-vcsjj|jj-vcs/jj]] · [link](https://github.com/jj-vcs/jj)
- [[2026-08-22_radar_protocolbuffersprotobuf|protocolbuffers/protobuf]] · [link](https://github.com/protocolbuffers/protobuf)
- [[2026-08-22_radar_TryGhostGhost|TryGhost/Ghost]] · [link](https://github.com/TryGhost/Ghost)
- [[2026-08-21_radar_nautechsystemsnautilus_trader|nautechsystems/nautilus_trader]] · [link](https://github.com/nautechsystems/nautilus_trader)
- [[2026-08-21_radar_foru17neko-master|foru17/neko-master]] · [link](https://github.com/foru17/neko-master)
- [[2026-08-21_radar_firecracker-microvmfirecracker|firecracker-microvm/firecracker]] · [link](https://github.com/firecracker-microvm/firecracker)
- [[2026-08-21_radar_bookorbitbookorbit|bookorbit/bookorbit]] · [link](https://github.com/bookorbit/bookorbit)
- [[2026-08-21_radar_Pumpkin-MCPumpkin|Pumpkin-MC/Pumpkin]] · [link](https://github.com/Pumpkin-MC/Pumpkin)
- [[2026-08-21_radar_OsmanticODS|Osmantic/ODS]] · [link](https://github.com/Osmantic/ODS)
- [[2026-08-21_radar_AprilNEAOpenLogi|AprilNEA/OpenLogi]] · [link](https://github.com/AprilNEA/OpenLogi)
- [[2026-08-21_radar_AdguardTeamAdGuardHome|AdguardTeam/AdGuardHome]] · [link](https://github.com/AdguardTeam/AdGuardHome)
- [[2026-08-20_radar_ruvnetRuView|ruvnet/RuView]] · [link](https://github.com/ruvnet/RuView)