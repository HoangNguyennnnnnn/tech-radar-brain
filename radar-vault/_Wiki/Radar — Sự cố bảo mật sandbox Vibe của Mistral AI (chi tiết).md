---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-29
status: draft
source_count: 2
---

# Sự cố bảo mật sandbox Vibe của Mistral AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự cố bảo mật sandbox Vibe của Mistral AI]] · 2 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Mistral AI đã phát thông báo khẩn cấp tới người dùng dịch vụ trợ lý Vibe về một sự cố xâm nhập dữ liệu. Kẻ tấn công chưa rõ danh tính đã truy cập vào các môi trường sandbox tạm thời được khởi tạo trong hai ngày 3 và 4/11/2026. Chỉ các sandbox đang chạy trong thời điểm vụ tấn công diễn ra mới bị ảnh hưởng, trong khi các môi trường khởi tạo trước hoặc sau thời gian này vẫn an toàn.

Tùy thuộc vào dữ liệu người dùng lưu trữ trên Vibe, các thông tin bị lộ có thể bao gồm mã nguồn trích xuất từ các kho lưu trữ GitHub, các tệp tin được tải lên và toàn bộ lịch sử tương tác phiên làm việc. Mistral AI khẳng định đã cô lập điểm truy cập trái phép trong vòng vài giờ, thu hồi các thông tin đăng nhập bị chiếm đoạt và vô hiệu hóa toàn bộ sandbox bị ảnh hưởng. Công ty khuyến cáo người dùng kiểm tra hoạt động tài khoản và lập tức đổi toàn bộ khoá bảo mật cũng như thông tin xác thực lưu trên nền tảng.

---

## Nguồn (2)
- [[2026-12-29_radar_The_Daily_Tuesday_29_December_|The Daily · Tuesday 29 December 2026 — Mistral warns Vibe users of possible code exposure]] · [link](https://ai.info/daily/2026-12-29) · 📅 Tue, 29 Dec 2026 00:32:30 GMT
- [[2026-12-29_radar_Mistral_AI_urges_Vibe_users_to|Mistral AI urges Vibe users to rotate credentials]] · [link](https://www.aiaffairs.com/news/mistral-ai-vibe-sandbox-breach-rotate-credentials/) · 📅 Tue, 29 Dec 2026 00:20:53 +0000
