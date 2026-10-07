---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-08-07
---

# Công cụ Bảo mật, Giám sát mạng và Quản lý Hệ thống (Security, Network — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Bảo mật, Giám sát mạng và Quản lý Hệ thống (Security, Network]] · 5 nguồn · 🗓 2026-08-07

## Tổng hợp đầy đủ

- **Kudu**: Ứng dụng dọn dẹp hệ thống và quét bảo mật 100% mã nguồn mở, không chứa quảng cáo hay telemetry. Kudu hỗ trợ dọn dẹp tệp tạm, bộ nhớ đệm trình duyệt, quản lý khởi động, dọn dẹp mạng (DNS, ARP cache), gỡ cài đặt phần mềm và phân tích dung lượng đĩa trực quan.
- **[[Radar — Công cụ Bảo mật, Giám sát mạng và Quản lý Hệ thống (Security, Network|Rayhunter]]**: Dự án do Tổ chức Biên giới Điện tử (EFF) phát triển nhằm phát hiện các thiết bị mô phỏng trạm sóng di động (IMSI catchers) dùng để theo dõi vị trí hoặc chặn thu sóng. Ban đầu được thiết kế cho thiết bị phát hotspot Orbic RC400L, nay đã hỗ trợ thêm một số thiết bị khác nhờ cộng đồng.
- **Warpgate**: Cổng bastion/PAM viết bằng Rust an toàn, cho phép ghi lại và phát lại trực tiếp các phiên truy cập (SSH, RDP, VNC) qua giao diện web quản trị. Warpgate hỗ trợ xác thực hai yếu tố (2FA) gốc, Single Sign-On (OIDC) và bảo vệ chống tấn công brute-force bằng cách chặn IP.
- **VulnClaw**: Công cụ kiểm thử xâm nhập ([[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]]) tự động bằng AI Agent. Người dùng nhập ngôn ngữ tự nhiên, hệ thống tự động thực hiện 4 vòng: Thu thập thông tin (quét cổng, nhận diện vân tay) -> Phát hiện lỗ hổng (CVE, cấu hình sai) -> Khai thác lỗ hổng (xác minh PoC) -> Tạo báo cáo cấu trúc. VulnClaw tích hợp cơ chế chống ảo giác bằng cách đối chiếu kết quả thực tế từ công cụ và hỗ trợ 13 nhà cung cấp LLM.
- **Authentik**: Giải pháp quản lý danh tính mã nguồn mở hỗ trợ tự lưu trữ (self-hosting) từ phòng thí nghiệm nhỏ đến cụm sản xuất lớn, đóng vai trò thay thế cho Okta, Auth0 hoặc Entra ID trong doanh nghiệp.

## Nguồn (5)
- [[2026-08-07_radar_AdventDevInckudu|AdventDevInc/kudu]] · [link](https://github.com/AdventDevInc/kudu)
- [[2026-08-07_radar_EFForgrayhunter|EFForg/rayhunter]] · [link](https://github.com/EFForg/rayhunter)
- [[2026-08-07_radar_warp-techwarpgate|warp-tech/warpgate]] · [link](https://github.com/warp-tech/warpgate)
- [[2026-08-07_radar_Unclecheng-liVulnClaw|Unclecheng-li/VulnClaw]] · [link](https://github.com/Unclecheng-li/VulnClaw)
- [[2026-08-07_radar_goauthentikauthentik|goauthentik/authentik]] · [link](https://github.com/goauthentik/authentik)