---
aliases:
- lỗ hổng
- kernel Linux
- 1Password
- rò rỉ dữ liệu
- CVE
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: 2026-12-03
---

# Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point

> ⚠️ Vấn đề · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Vấn đề

- Lỗ hổng kernel Linux nghiêm trọng: nfs2root cho phép ai với tới cổng NFS 2049 ghi vào bộ nhớ kernel trước xác thực, tồn tại từ 2014 (CVE-2026-99362, CVSS 9.8) [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|nguồn]]; usb2shell chiếm root chỉ bằng cắm thiết bị USB [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|nguồn]]. · 🗓 2026-12-03
- Tấn công chuỗi cung ứng qua tài khoản nhân viên: kẻ tấn công chiếm GitHub công ty của một nhân viên 1Password, đẩy [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] vào backend và tải dữ liệu quản trị liên quan khách hàng [[2026-11-26_radar_1Password_Security_Incident|nguồn]]. · 🗓 2026-12-03
- Thiết bị và dịch vụ đang bị khai thác: dịch vụ quản lý từ xa của GL.iNet bị khai thác để vào router, KVM của khách [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|nguồn]]; chiến dịch xâm nhập đang diễn ra nhắm máy chủ quản lý Check Point [[2026-11-25_radar_Active_intrusion_campaign_agai|nguồn]]; gần 2 tỷ thông tin đăng nhập lộ trong CSDL công khai [[2026-11-30_radar_Nearly_2B_credentials_exposed_|nguồn]]. · 🗓 2026-12-03

## Điểm chính

- Kernel Linux: nfs2root (CVSS 9.8, có từ 2014) do agent Antara của OpenSec tìm ra [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|nguồn]]; usb2shell [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|nguồn]]; thời gian vá bảo mật của Ubuntu bị phàn nàn là chậm [[2026-11-26_radar_Slow_Ubuntu_security_response_|nguồn]].
- Sự cố doanh nghiệp: 1Password [[2026-11-26_radar_1Password_Security_Incident|nguồn]]; GL.iNet [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|nguồn]]; Check Point [[2026-11-25_radar_Active_intrusion_campaign_agai|nguồn]]; gần 2 tỷ thông tin đăng nhập bị lộ [[2026-11-30_radar_Nearly_2B_credentials_exposed_|nguồn]].
- Nghiên cứu: agent LLM phân loại cảnh báo trong phát hiện–phản ứng, so với phân loại tĩnh và đồ thị, có thử né tránh đối kháng [[2026-11-28_radar_Dynamic_Reasoning_in_Next-Gen_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point (chi tiết)|Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point — chi tiết]]

## Nguồn (8)
- [[2026-11-28_radar_Dynamic_Reasoning_in_Next-Gen_|Dynamic Reasoning in Next-Gen Detection and Response: An Empirical Study of LLM Triage, Reinforcement Tuning, and Adversarial Evasion]] · [link](https://arxiv.org/abs/2611.33470) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Usb2shell_Root_on_Linux_from_a|Usb2shell: Root on Linux from a USB Plug-In]] · [link](https://usb2shell.com/) · 📅 Mon, 30 Nov 2026 21:26:04 +0000
- [[2026-11-30_radar_Nearly_2B_credentials_exposed_|Nearly 2B credentials exposed in a publicly accessible database]] · [link](https://www.expressvpn.com/research/2billion-credentials-exposed) · 📅 Sun, 29 Nov 2026 17:26:09 +0000
- [[2026-11-26_radar_Slow_Ubuntu_security_response_|Slow Ubuntu security response times]] · [link](https://www.openwall.com/lists/oss-security/2026/11/25/9) · 📅 Wed, 25 Nov 2026 20:38:00 +0000
- [[2026-11-26_radar_Nfs2root_A_12-year-old_pre-aut|Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel's NFS server]] · [link](https://opensec.in/blog/nfs2root-cve-2026-99362) · 📅 Wed, 25 Nov 2026 20:35:50 +0000
- [[2026-11-26_radar_1Password_Security_Incident|1Password Security Incident]] · [link](https://1password.com/blog/update-on-nov-2026-security-incident) · 📅 Wed, 25 Nov 2026 17:18:26 +0000
- [[2026-11-25_radar_Active_intrusion_campaign_agai|Active intrusion campaign against Check Point security management servers]] · [link](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) · 📅 Tue, 24 Nov 2026 16:32:17 +0000
- [[2026-11-23_radar_GLiNet_Security_Notice_2026-11|GL.iNet Security Notice 2026-11-20]] · [link](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) · 📅 Sun, 22 Nov 2026 23:06:37 +0000