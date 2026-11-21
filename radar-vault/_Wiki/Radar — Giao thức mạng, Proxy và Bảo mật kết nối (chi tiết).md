---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-17'
---

# Giao thức mạng, Proxy và Bảo mật kết nối — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối]] · 2 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Bảng điều khiển [[Radar — Ứng dụng AI cá nhân & Công cụ hỗ trợ đời sống|Proxy]] cá nhân**: `BPB-Worker-Panel` là dự án nguồn mở giúp triển khai nhanh các cấu hình proxy bảo mật (VLESS, Trojan, Wireguard/Warp) thông qua Cloudflare Workers và Pages chỉ trong vài giây. Công cụ này tích hợp máy chủ DoH (DNS over HTTPS) tùy chỉnh, hỗ trợ các quy tắc định tuyến toàn diện (bỏ qua lưu lượng Iran/Trung Quốc/Nga, chặn quảng cáo, mã độc, nội dung người lớn) và hỗ trợ Fragment để duy trì kết nối khi bị nhà mạng chặn.
- **Triển khai giao thức thế hệ mới**: `quiche` của Cloudflare cung cấp API cấp thấp để xử lý các gói tin QUIC và quản lý trạng thái kết nối. Ứng dụng chịu trách nhiệm xử lý I/O và vòng lặp sự kiện. Thư viện này là nền tảng cho hỗ trợ [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|HTTP/3]] trên mạng lưới biên của [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|Cloudflare]], đồng thời được Android sử dụng để triển khai DNS over [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|HTTP/3]] và tích hợp vào `curl` để hỗ trợ [[Radar — Giao thức mạng, Proxy và Bảo mật kết nối|HTTP/3]].

## Nguồn (2)
- [[2026-08-19_radar_bia-pain-bacheBPB-Worker-Panel|bia-pain-bache/BPB-Worker-Panel]] · [link](https://github.com/bia-pain-bache/BPB-Worker-Panel)
- [[2026-08-19_radar_cloudflarequiche|cloudflare/quiche]] · [link](https://github.com/cloudflare/quiche)

## Liên quan
- [[Radar — Công cụ và Nền tảng Mạng & Truy cập]]
- [[Radar — Giải pháp Vượt tường lửa và Bảo mật Mạng]]
- [[Radar — Ứng dụng & Tiện ích nguồn mở nổi bật]]