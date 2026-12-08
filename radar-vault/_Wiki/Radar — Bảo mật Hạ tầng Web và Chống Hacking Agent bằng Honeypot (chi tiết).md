---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-12-05'
---

# Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nhóm bảo mật Google Chrome đã đưa ra lộ trình siết chặt an toàn HTTPS để chuẩn bị cho kỷ nguyên Mật mã Hậu Kỳ Lượng tử (PQC). Từ ngày 15/03/2027, Chrome sẽ ngưng tin tưởng các khóa của Cơ quan Chứng thực (CA) dựa trên thuật toán ECDSA P-256 (secp256r1). Các quản trị viên trang web được yêu cầu chuyển sang các chứng chỉ tuân thủ CNSA 1.0 và áp dụng cơ chế trao đổi khóa lai ML-KEM (X25519MLKEM768) cũng như chứng chỉ Merkle Tree (MTCs).

Ở một khía cạnh bảo mật AI khác, dự án mã nguồn mở [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|ArtexPot]] giới thiệu cơ chế phòng thủ phản công nhắm vào các tự động agent kiểm thử xâm nhập ([[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|pentest]] agent) như [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|ARTEX]]. Thay vì dùng Prompt Injection, [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|ArtexPot]] tạo ra 7 mục tiêu giả lập chứa thông tin agent thèm muốn (mã nguồn, khóa truy cập, file exploit). Khi agent xử lý các dữ liệu này theo cơ chế thông thường, [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] của [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|honeypot]] sẽ kích hoạt và chiếm quyền điều khiển thực thi mã tùy ý (arbitrary code execution) ngay bên trong container Docker của agent tấn công.

---

## Nguồn (2)
- [[2026-12-04_radar_Honeypots_that_hack_the_hackin|Honeypots that hack the hacking agent back]] · [link](https://github.com/NebuSec/ArtexPot) · 📅 Thu, 03 Dec 2026 21:20:34 +0000
- [[2026-12-04_radar_Keeping_HTTPS_Connections_Safe|Keeping HTTPS Connections Safe in Chrome]] · [link](https://blog.google/security/keeping-https-connections-safe-in-chrome/) · 📅 Fri, 04 Dec 2026 05:16:56 +0000

## Liên quan
- [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic]]