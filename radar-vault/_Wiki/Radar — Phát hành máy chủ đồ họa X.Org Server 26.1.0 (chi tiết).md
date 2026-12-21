---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Phát hành máy chủ đồ họa X.Org Server 26.1.0 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Dự án X.Org chính thức công bố phiên bản Xserver 26.1.0, đánh dấu bản cập nhật lớn đầu tiên sau 5 năm. Đợt phát hành này bao gồm toàn bộ các máy chủ hiển thị truyền thống ngoài Xwayland, phục vụ đa dạng nền tảng từ Linux, macOS (Xquartz) đến Microsoft Windows (Xwin), cùng các máy chủ ảo như Xephyr, Xnest và Xvfb.

Nhóm phát triển khuyến nghị các nhà quản trị và đóng gói hệ thống nên biên dịch [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Xorg]] server 26.1.0 cùng thư viện `libpciaccess` phiên bản 0.19 (ra mắt tháng 3/2026) trở lên. Nguyên nhân là một số bản sửa lỗi quan trọng trong mã nguồn phụ thuộc vào API mới của thư viện này và chỉ được phát hiện tại thời điểm cấu hình biên dịch bằng Meson.

---

## Nguồn (1)
- [[2026-12-17_radar_Xorg-Server_2610|Xorg-Server 26.1.0]] · [link](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) · 📅 Wed, 16 Dec 2026 19:55:58 +0000