---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Ansible Galaxy
- Starlink
- Windows 3.1
- Zero-day Vulnerability
- Kernel Exploitation
- Musl Mallocng
updated: '2026-12-29'
status: draft
source_count: 3
---

# Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-29

## Vấn đề

- Chợ ứng dụng Ansible Galaxy bị tấn công qua lỗ hổng Zero-day, làm tăng nguy cơ phát tán mã độc đến hàng triệu hệ thống tự động hóa toàn cầu và buộc toàn bộ hạ tầng phải ngoại tuyến khẩn cấp. · 🗓 2026-12-29
- Trạm đầu cuối Starlink (User Terminal) tồn tại chuỗi lỗ hổng cho phép thực thi mã từ xa (RCE) và thoát khỏi sandbox bằng khai thác Kernel chỉ qua mạng nội bộ (LAN). · 🗓 2026-12-29
- Mã nguồn hệ điều hành Windows 3.1 bị rò rỉ công khai trên mạng, gây rủi ro an ninh cho các hệ thống nhúng lâu đời còn vận hành. · 🗓 2026-12-29

## Điểm chính

- Ansible Galaxy bị xâm nhập hạ tầng sản xuất ngày 26/12/2026 qua Zero-day, Red Hat đã phải đóng cửa hệ thống để điều tra.
- Các nhà nghiên cứu bảo mật trình diễn chuỗi tấn công full-chain chiếm quyền điều khiển Starlink Dish qua mạng nội bộ mà không cần can thiệp vật lý.
- Mã nguồn Windows 3.1 bị rò rỉ toàn bộ trên Internet.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng (chi tiết)|Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng — chi tiết]]

## Nguồn (3)
- [[2026-12-29_radar_A_SpaceX_Odyssey_Hacking_the_S|A SpaceX Odyssey: Hacking the Starlink User Terminal]] · [link](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) · 📅 Mon, 28 Dec 2026 13:07:00 +0000
- [[2026-12-28_radar_Windows_31_source_code_leaked|Windows 3.1 source code leaked]] · [link](https://www.osnews.com/story/147188/windows-3-1-source-code-leaked/) · 📅 Sun, 27 Dec 2026 16:58:30 +0000
- [[2026-12-29_radar_Major_breach_of_Ansibles_offic|Major breach of Ansible's official registry]] · [link](https://lava.security/blog/ansible-galaxy-compromise) · 📅 Mon, 28 Dec 2026 17:00:54 +0000

## Liên quan
- [[Radar — Lỗ hổng thực thi lệnh từ xa nghiêm trọng CVE-2026-128988 trong PHP]]
- [[Radar — Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian]]
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]]