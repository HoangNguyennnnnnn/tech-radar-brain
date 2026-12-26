---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-08
---

# Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point]] · 10 nguồn · 🗓 2026-12-08

## Tổng hợp đầy đủ

Tổng hợp các tin về [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]], sự cố an ninh mạng và nghiên cứu về phát hiện–phản ứng:

- Nghiên cứu thực nghiệm phát hiện–phản ứng thế hệ mới: so phân loại tĩnh, hợp nhất tín hiệu đồ thị và agent LLM phân loại cảnh báo dưới giới hạn thời gian của analyst (56 kịch bản [[Radar — Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích|tái lập]]), kèm thử né tránh đối kháng. [[2026-11-28_radar_Dynamic_Reasoning_in_Next-Gen_|nguồn]]
- usb2shell: [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] chiếm root Linux chỉ bằng cắm thiết bị USB (Cynthion) vào kernel [[Radar — Lỗ hổng Backdoor cài cắm trong gói anacron trên hệ điều hành Debian|Debian]] 6.12.22 bản chuẩn; lần thử thứ ba chạy lệnh dưới quyền root. [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|nguồn]]
- Gần 2 tỷ thông tin đăng nhập lộ trong CSDL công khai (Jeremiah Fowler, công bố qua ExpressVPN), có thể từ chợ đen ngầm hoặc một bộ dữ liệu nghiên cứu. [[2026-11-30_radar_Nearly_2B_credentials_exposed_|nguồn]]
- Thảo luận trên oss-security (Openwall) về thời gian phản hồi bản vá bảo mật chậm của Ubuntu. [[2026-11-26_radar_Slow_Ubuntu_security_response_|nguồn]]
- nfs2root: lỗi tràn heap trước xác thực trong NFS server của [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|kernel Linux]] tồn tại từ 2014 ([[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|CVE]]-2026-99362, CVSS 9.8) — ai với tới cổng 2049 cũng ghi được vào bộ nhớ kernel; agent Antara của OpenSec tìm ra và lấy được root shell. [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|nguồn]]
- Sự cố bảo mật [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|1Password]]: từ 19/11 kẻ tấn công chiếm tài khoản GitHub công ty của một nhân viên, truy cập mã nguồn, đẩy mã độc vào dịch vụ backend và tải về dữ liệu quản trị liên quan đến khách hàng. [[2026-11-26_radar_1Password_Security_Incident|nguồn]]
- GreyNoise phát hiện chiến dịch xâm nhập đang diễn ra nhắm vào máy chủ quản lý bảo mật Check Point. [[2026-11-25_radar_Active_intrusion_campaign_agai|nguồn]]
- GL.iNet: [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] trong dịch vụ quản lý từ xa trên đám mây bị khai thác ngày 20/11 để truy cập trái phép router và KVM của khách hàng. [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|nguồn]]
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|CVE]]-2026-139281 (CVSS 9.1): [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|Lỗ hổng]] nghiêm trọng tồn tại 21 năm trong [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|kernel Linux]] do ANSSI (Pháp) phát hiện tại `nf_conntrack_reasm.c` thuộc bộ ghép phân đoạn IPv6 của [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|Netfilter]]. Hàm `find_prev_fhdr()` dùng biến `u8` lưu vị trí Next Header, khi chuỗi extension header > 255 byte gây tràn số về 0, làm tường lửa kiểm tra sai trạng thái và bỏ qua các quy tắc chặn của iptables/nftables. Đã được vá trên các bản kernel 5.10.275, 5.15.226, 6.1.193, 6.6.163, 6.12.119, 7.3.6 và 7.4-rc1.
- [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|CVE]]-2026-143532 (CVSS 7.8): [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|Lỗ hổng]] trong cơ chế TCP của [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|kernel Linux]] (từ bản 4.11 đến 7.4-rc3) do Juan Agustin Niccolini báo cáo. Mã tối ưu hóa vô tình bỏ qua bước kiểm tra xung đột cổng trong điều kiện nhất định, cho phép tiến trình/người dùng thông thường chiếm quyền tái sử dụng cổng TCP (đặc biệt là cổng nghe `0.0.0.0`) của tiến trình khác. Bản vá chính thức đã có trên kernel `7.4-rc4` và được backport về các bản stable.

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