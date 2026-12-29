---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Mistral AI
- Vibe Assistant
- Sandbox
- Revoke Credentials
- Rò rỉ mã nguồn
updated: '2026-12-29'
status: draft
source_count: 2
---

# Sự cố bảo mật sandbox Vibe của Mistral AI

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-12-29

## Vấn đề

- Bên thứ ba chưa xác định đã xâm nhập trái phép vào các không gian làm việc tạm thời (sandbox) của trợ lý Vibe thuộc Mistral AI. · 🗓 2026-12-29
- Người dùng bị rò rỉ mã nguồn từ GitHub, tệp tải lên và lịch sử phiên làm việc, buộc phải thu hồi và thay mới toàn bộ thông tin đăng nhập. · 🗓 2026-12-29

## Điểm chính

- Mistral AI phát hiện kẻ tấn công truy cập vào các sandbox tạo trong ngày 3 và 4/11/2026 đang hoạt động tại thời điểm tấn công.
- Các dịch vụ bị ảnh hưởng trực tiếp gồm Vibe Code và Vibe Work.
- Mistral đã ngăn chặn truy cập trong vòng vài giờ và phát thư cảnh báo người dùng từ ngày 24/12/2026.
- Công ty yêu cầu người dùng thay đổi secret và credential đã lưu trên hệ thống để tránh bị lợi dụng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sự cố bảo mật sandbox Vibe của Mistral AI (chi tiết)|Sự cố bảo mật sandbox Vibe của Mistral AI — chi tiết]]

## Nguồn (2)
- [[2026-12-29_radar_The_Daily_Tuesday_29_December_|The Daily · Tuesday 29 December 2026 — Mistral warns Vibe users of possible code exposure]] · [link](https://ai.info/daily/2026-12-29) · 📅 Tue, 29 Dec 2026 00:32:30 GMT
- [[2026-12-29_radar_Mistral_AI_urges_Vibe_users_to|Mistral AI urges Vibe users to rotate credentials]] · [link](https://www.aiaffairs.com/news/mistral-ai-vibe-sandbox-breach-rotate-credentials/) · 📅 Tue, 29 Dec 2026 00:20:53 +0000

## Liên quan
- [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn]]