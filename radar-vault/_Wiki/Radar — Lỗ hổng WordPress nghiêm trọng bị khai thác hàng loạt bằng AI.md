---
type: note
aliases:
- CVE-2026-63030
- CVE-2026-60137
- wp2shell
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-22'
---

# Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-07-21

## Điểm chính

- Hai lỗ hổng bảo mật mới của WordPress (CVE-2026-63030 và CVE-2026-60137) đang bị tin tặc khai thác trên diện rộng ngay sau khi bản vá được phát hành.
- Ước tính có khoảng 15% trong số hơn 400 triệu trang web WordPress (khoảng 90 triệu trang) chạy các phiên bản lỗi (6.9.0–6.9.4 và 7.0.0–7.0.1) có nguy cơ bị tấn công.
- Nhà nghiên cứu bảo mật Adam Kues đã tái dựng thành công chuỗi khai thác thực thi mã từ xa (RCE) chỉ với chi phí 25 USD bằng cách sử dụng mô hình AI mới GPT-5.6 Sol Ultra.
- Các công ty bảo mật như Patchstack, Hexastrike và WatchTowr xác nhận việc khai thác trong thực tế diễn ra chỉ vài giờ sau khi thông tin lỗ hổng được công bố vào thứ Sáu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI (chi tiết)|Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI — chi tiết]]

## Nguồn (3)
- [[2026-07-21_radar_Attackers_pummel_critical_Word|Attackers pummel critical WordPress vuln to create all sorts of mischief]] · [link](https://www.theregister.com/security/2026/07/20/attackers-pummel-critical-wordpress-vuln-to-create-all-sorts-of-mischief/5275265) · 📅 Mon, 20 Jul 2026 23:57:51 +0200
- [[2026-07-21_radar_Hackers_are_exploiting_recentl|Hackers are exploiting recently patched WordPress bugs, putting millions of websites at risk]] · [link](https://techcrunch.com/2026/07/20/hackers-are-exploiting-recently-patched-wordpress-bugs-putting-millions-of-websites-at-risk/) · 📅 Mon, 20 Jul 2026 15:35:37 +0000
- [[2026-07-21_radar_Exploit_brokers_pay_500k_for_W|Exploit brokers pay $500k for WordPress RCEs. I found one with GPT5.6 and $25]] · [link](https://slcyber.io/research-center/exploit-brokers-pay-500000-for-a-wordpress-rce-i-found-one-with-gpt5-6/) · 📅 Mon, 20 Jul 2026 08:13:36 +0000

## Liên quan
- [[Radar — Rủi ro, An toàn và Tranh cãi AI]]
- [[Radar — Lỗ hổng thực thi lệnh từ xa nghiêm trọng CVE-2026-128988 trong PHP]]
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]]
- [[Radar — An ninh mạng, Bảo mật thông tin và Quyền riêng tư người dùng (chi tiết)]]
- [[Radar — An ninh mạng, Bảo mật thông tin và Quyền riêng tư người dùng]]
- [[Radar — An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu]]