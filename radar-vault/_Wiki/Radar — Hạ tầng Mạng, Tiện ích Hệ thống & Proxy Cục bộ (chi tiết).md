---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-11-30
status: draft
source_count: 5
---

# Hạ tầng Mạng, Tiện ích Hệ thống & Proxy Cục bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Mạng, Tiện ích Hệ thống & Proxy Cục bộ]] · 5 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Hạ tầng mạng và công cụ tối ưu hóa hệ thống máy tính:
- **NGINX**: Cập nhật tài liệu hướng dẫn cho người mới bắt đầu về cấu hình SSL/TLS, cân bằng tải (load balancing), giới hạn tốc độ (rate limiting) và bộ nhớ đệm (caching).
- **BleachBit & Vorssaint-utils**: BleachBit giúp giải phóng dung lượng đĩa và bảo vệ quyền riêng tư cho Windows/Linux. Vorssaint là bộ tiện ích tất cả trong một cho menu bar trên macOS (điều chỉnh âm lượng từng ứng dụng, quản lý cửa sổ, lịch sử clipboard, theo dõi hệ thống) không chứa telemetry.
- **AIVPN & Honk**: AIVPN thử nghiệm ngụy trang lưu lượng UDP (giả lập STUN/QUIC) và tra cứu phiên độ trễ O(1) để vượt qua kiểm tra DPI. Honk là engine proxy xuyên suốt chạy trên Linux viết bằng Rust, sử dụng TC eBPF tương thích với cú pháp của dae và API của Clash/sing-box.

---

## Nguồn (5)
- [[2026-11-21_radar_nginxnginx|nginx/nginx]] · [link](https://github.com/nginx/nginx)
- [[2026-11-03_radar_bleachbitbleachbit|bleachbit/bleachbit]] · [link](https://github.com/bleachbit/bleachbit)
- [[2026-11-02_radar_vorssaintvorssaint-utils|vorssaint/vorssaint-utils]] · [link](https://github.com/vorssaint/vorssaint-utils)
- [[2026-11-01_radar_infosave2007aivpn|infosave2007/aivpn]] · [link](https://github.com/infosave2007/aivpn)
- [[2026-11-01_radar_daeuniversehonk|daeuniverse/honk]] · [link](https://github.com/daeuniverse/honk)
