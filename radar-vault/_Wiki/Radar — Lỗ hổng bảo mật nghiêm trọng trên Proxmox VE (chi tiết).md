---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng bảo mật nghiêm trọng trên Proxmox VE]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Vào ngày 22/12/2026, Proxmox đã phát hành bản cập nhật cho `spiceterm` và `vncterm`:
- **Bản chất kỹ thuật (CVE-2026-157312):** Lỗi tràn số nguyên xảy ra trong `spiceterm` – trình giả lập terminal do host khởi chạy để phục vụ kết nối SPICE console. Do `spiceterm` vận hành dưới quyền `root` trên hệ điều hành host, một tài khoản bị giới hạn chỉ có quyền vào console của một container đơn lẻ có thể gửi kích thước màn hình cực lớn, làm tràn bộ nhớ và thực thi mã tùy ý với quyền cao nhất trên host.
- **Phạm vi ảnh hưởng:** Đã xác nhận khai thác thành công trên Proxmox VE 9.3. Khuyến nghị các quản trị viên hệ thống cần tiến hành cập nhật lên `spiceterm 3.4.3` hoặc mới hơn ngay lập tức để khắc phục lỗ hổng.

---

## Nguồn (1)
- [[2026-12-27_radar_Proxmox_VE_flaw_lets_container|Proxmox VE flaw lets container console users run commands as root on the host]] · [link](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) · 📅 Sat, 26 Dec 2026 17:35:31 +0000
