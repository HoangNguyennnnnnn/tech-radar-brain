---
type: note
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-01'
---

# Mạng phi tập trung, Bảo mật và Vượt tường lửa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mạng phi tập trung, Bảo mật và Vượt tường lửa]] · 5 nguồn · 🗓 2026-07-28

## Tổng hợp đầy đủ

Các giải pháp mạng thế hệ mới tập trung vào khả năng kết nối trực tiếp, vượt qua các rào cản kiểm duyệt và hoạt động không cần hạ tầng máy chủ trung tâm:
- **Kết nối ngang hàng thông minh**: `iroh` loại bỏ sự phụ thuộc vào địa chỉ IP tĩnh bằng cách cho phép các thiết bị kết nối trực tiếp thông qua khóa công khai (public key). Thư viện tự động thực hiện kỹ thuật hole-punching để thiết lập đường truyền trực tiếp nhanh nhất, hoặc tự động chuyển hướng qua các máy chủ chuyển tiếp công cộng nếu thất bại. Dự án tích hợp sẵn các giao thức truyền tải dữ liệu lớn (`iroh-blobs`) và mạng phân phối tin nhắn (`iroh-gossip`).
- **Vượt kiểm duyệt và ngụy trang lưu lượng**: `Amnezia VPN` đơn giản hóa việc tự vận hành máy chủ VPN bằng cách tự động thiết lập các container Docker trên máy chủ cá nhân của người dùng qua giao thức SSH. Nó hỗ trợ các công nghệ ngụy trang lưu lượng tiên tiến như OpenVPN over Cloak, Shadowsocks và XRay để vượt qua các bộ lọc DPI. Trong khi đó, `mhrv-rs` (viết bằng Rust) cung cấp giải pháp vượt chặn DPI siêu nhẹ (~3MB) bằng cách chuyển tiếp lưu lượng qua Google Apps Script miễn phí, khiến nhà mạng chỉ nhìn thấy lưu lượng mã hóa hướng tới tên miền hợp pháp `www.google.com`.
- **Nhắn tin ngoại tuyến qua Bluetooth Mesh**: `bitchat` xây dựng một kiến trúc nhắn tin lai (hybrid). Khi không có Internet, ứng dụng tự động thiết lập mạng lưới Bluetooth mesh giữa các thiết bị trong phạm vi để truyền tin đa bước (multi-hop) được mã hóa bằng Noise Protocol. Khi có Internet, hệ thống tự động chuyển sang giao thức Nostr phi tập trung để liên lạc toàn cầu, hỗ trợ các kênh trò chuyện dựa trên tọa độ địa lý (geohash) và tính năng xóa sạch dữ liệu khẩn cấp (emergency wipe).

---

## Nguồn (5)
- [[2026-07-28_radar_therealalephMasterHttpRelayVPN|therealaleph/MasterHttpRelayVPN-RUST]] · [link](https://github.com/therealaleph/MasterHttpRelayVPN-RUST)
- [[2026-07-28_radar_n0-computeriroh|n0-computer/iroh]] · [link](https://github.com/n0-computer/iroh)
- [[2026-07-28_radar_amnezia-vpnamnezia-client|amnezia-vpn/amnezia-client]] · [link](https://github.com/amnezia-vpn/amnezia-client)
- [[2026-07-28_radar_permissionlesstechbitchat-andr|permissionlesstech/bitchat-android]] · [link](https://github.com/permissionlesstech/bitchat-android)
- [[2026-07-27_radar_permissionlesstechbitchat|permissionlesstech/bitchat]] · [link](https://github.com/permissionlesstech/bitchat)

## Liên quan
- [[Radar — Bảo mật, Quyền riêng tư và Mạng]]
- [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung]]
- [[Radar — Bảo mật, Mạng & Công cụ tiện ích]]