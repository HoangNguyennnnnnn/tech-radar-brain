---
type: note
aliases:
- lỗ hổng
- kernel Linux
- 1Password
- rò rỉ dữ liệu
- CVE
- Linux Kernel
- CVE-2026-139281
- CVE-2026-143532
- Netfilter
- Firewall Bypass
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-29'
---

# Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point

> ⚠️ Vấn đề · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-08

## Vấn đề

- Lỗ hổng kernel Linux nghiêm trọng: nfs2root cho phép ai với tới cổng NFS 2049 ghi vào bộ nhớ kernel trước xác thực, tồn tại từ 2014 (CVE-2026-99362, CVSS 9.8) [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|nguồn]]; usb2shell chiếm root chỉ bằng cắm thiết bị USB [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|nguồn]]. · 🗓 2026-12-03
- Tấn công chuỗi cung ứng qua tài khoản nhân viên: kẻ tấn công chiếm GitHub công ty của một nhân viên [[Radar — Lỗ hổng rò rỉ dữ liệu qua tính năng Tự động điền của 1Password|1Password]], đẩy [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] vào backend và tải dữ liệu quản trị liên quan khách hàng [[2026-11-26_radar_1Password_Security_Incident|nguồn]]. · 🗓 2026-12-03
- Thiết bị và dịch vụ đang bị khai thác: dịch vụ quản lý từ xa của GL.iNet bị khai thác để vào router, KVM của khách [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|nguồn]]; chiến dịch xâm nhập đang diễn ra nhắm máy chủ quản lý Check Point [[2026-11-25_radar_Active_intrusion_campaign_agai|nguồn]]; gần 2 tỷ thông tin đăng nhập lộ trong CSDL công khai [[2026-11-30_radar_Nearly_2B_credentials_exposed_|nguồn]]. · 🗓 2026-12-03
- Lỗ hổng 21 năm (CVE-2026-139281) trong IPv6 conntrack cho phép kẻ tấn công gửi gói tin tinh chỉnh để vượt qua tường lửa stateful (iptables/nftables) và truy cập các dịch vụ nội bộ bị chặn. · 🗓 2026-12-08
- Lỗ hổng CVE-2026-143532 cho phép tiến trình hoặc người dùng không có đặc quyền (unprivileged) chiếm đoạt (hijack) cổng TCP đang lắng nghe trên địa chỉ `0.0.0.0` của người dùng khác và đánh cắp toàn bộ lưu lượng mạng. · 🗓 2026-12-08

## Điểm chính

- Công bố lỗ hổng nghiêm trọng CVE-2026-139281 (điểm CVSS 9.1) tồn tại suốt 21 năm (từ kernel 2.6.15 năm 2006 đến 7.3.x) trong mô-đun xử lý IPv6 Netfilter.
- Phát hiện lỗ hổng CVE-2026-143532 (điểm CVSS 7.8) ảnh hưởng từ Linux kernel 4.11 (năm 2017) đến 7.4-rc3 xuất phát từ một tối ưu hóa hiệu năng bỏ qua bước kiểm tra xung đột cổng TCP.
- Cả hai lỗ hổng đều không yêu cầu xác thực trước để khai thác.
- Các bản vá khẩn cấp đã được phát hành trên các phiên bản Linux kernel LTS và mainline.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point (chi tiết)|Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point — chi tiết]]

## Nguồn (10)
- [[2026-12-08_radar_21-year-old_Linux_kernel_flaw_|21-year-old Linux kernel flaw enables firewall bypass via crafted IPv6 packets]] · [link](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) · 📅 Mon, 07 Dec 2026 21:20:41 +0000
- [[2026-12-08_radar_Unprivileged_users_can_hijack_|Unprivileged users can hijack TCP ports on Linux kernels since 4.11]] · [link](https://www.openwall.com/lists/oss-security/2026/12/07/3) · 📅 Mon, 07 Dec 2026 21:06:26 +0000
- [[2026-11-28_radar_Dynamic_Reasoning_in_Next-Gen_|Dynamic Reasoning in Next-Gen Detection and Response: An Empirical Study of LLM Triage, Reinforcement Tuning, and Adversarial Evasion]] · [link](https://arxiv.org/abs/2611.33470) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|Usb2shell: Root on Linux from a USB Plug-In]] · [link](https://usb2shell.com/) · 📅 Mon, 30 Nov 2026 21:26:04 +0000
- [[2026-11-30_radar_Nearly_2B_credentials_exposed_|Nearly 2B credentials exposed in a publicly accessible database]] · [link](https://www.expressvpn.com/research/2billion-credentials-exposed) · 📅 Sun, 29 Nov 2026 17:26:09 +0000
- [[2026-11-26_radar_Slow_Ubuntu_security_response_|Slow Ubuntu security response times]] · [link](https://www.openwall.com/lists/oss-security/2026/11/25/9) · 📅 Wed, 25 Nov 2026 20:38:00 +0000
- [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel's NFS server]] · [link](https://opensec.in/blog/nfs2root-cve-2026-99362) · 📅 Wed, 25 Nov 2026 20:35:50 +0000
- [[2026-11-26_radar_1Password_Security_Incident|1Password Security Incident]] · [link](https://1password.com/blog/update-on-nov-2026-security-incident) · 📅 Wed, 25 Nov 2026 17:18:26 +0000
- [[2026-11-25_radar_Active_intrusion_campaign_agai|Active intrusion campaign against Check Point security management servers]] · [link](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) · 📅 Tue, 24 Nov 2026 16:32:17 +0000
- [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|GL.iNet Security Notice 2026-11-20]] · [link](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) · 📅 Sun, 22 Nov 2026 23:06:37 +0000

## Liên quan
- [[Radar — Sự cố Bảo mật và Khai thác Lỗ hổng Hạ tầng]]
- [[Radar — Lỗ hổng thực thi lệnh từ xa nghiêm trọng CVE-2026-128988 trong PHP]]
- [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis]]
- [[Radar — Sự cố Bảo mật và Lỗ hổng Phần mềm Nghiêm trọng]]
- [[Radar — Chuỗi lỗ hổng thực thi mã từ xa nguy cơ tối đa (CVSS 10.0) trên TeamViewer]]
- [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI]]
- [[Radar — Bảo mật, An ninh mạng và Quyền riêng tư dữ liệu]]