---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Các công cụ hỗ trợ kiểm thử, tự động hóa và OSINT trên Web — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các công cụ hỗ trợ kiểm thử, tự động hóa và OSINT trên Web]] · 4 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Tóm tắt nhóm các sản phẩm/công cụ web sáng tạo từ cộng đồng developer (Show HN):

1. **TabRetake**: Giải quyết khó khăn của các kỹ sư phần mềm khi phải quay lại video demo sản phẩm mỗi lần cập nhật mã nguồn. Bằng cách định nghĩa hành vi trong tệp JSON (hoặc ra lệnh cho Claude Code/Codex), TabRetake sử dụng Playwright để điều khiển trình duyệt thật và FFmpeg để xuất ra các định dạng GIF, MP4 (tỷ lệ 16:9 hoặc 9:16) hoàn toàn cục bộ trên máy.
2. **Relief Map 3D**: Trình diễn tương tác độc đáo tích hợp Mapbox và dữ liệu [[Radar — Ứng dụng mã nguồn mở thú vị trên Show HN — desktop, bản đồ, giả lập|OpenStreetMap]]. Người dùng có thể tìm địa điểm bất kỳ, tạo một đám mây phía trên và quan sát hạt mưa rơi xuống, tạo thành các dòng chảy mô phỏng chính xác theo đường nét địa hình thực tế.
3. **MailAccess**: Công cụ OSINT dạng Chrome extension dành cho Gmail. Ngay khi mở một email, tiện ích sẽ phân tích tiêu đề (header), độ tuổi tên miền, địa chỉ reply-to và truy tìm thông tin danh tính thực tế của người gửi để cảnh báo rủi ro an toàn thông tin.
4. **QR Torture Lab**: Nền tảng kiểm thử mã QR chạy hoàn toàn trên trình duyệt với 112 thử nghiệm phân thành 7 trạng thái khắc nghiệt (nhiễu mờ, lóa sáng, thiếu sáng, biến dạng hình học, bị gấp, trầy xước, bị che). Kết quả thử nghiệm cho thấy hai thư viện giải mã phổ biến là jsQR và ZXing có sự bất đồng kết quả tới 9,8% trên cùng một bức hình đầu vào.

---

## Nguồn (4)
- [[2026-12-17_radar_Show_HN_TabRetake_Re-record_ap|Show HN: TabRetake – Re-record app demos from JSON using Playwright and FFmpeg]] · [link](https://github.com/gnawbit/tabretake) · 📅 Mon, 14 Dec 2026 14:10:09 +0000
- [[2026-12-17_radar_Show_HN_A_relief_map_you_can_p|Show HN: A relief map you can pour water on]] · [link](https://tactile.earth/cloudburst/) · 📅 Wed, 16 Dec 2026 19:01:09 +0000
- [[2026-12-17_radar_Show_HN_I_made_a_Gmail_extensi|Show HN: I made a Gmail extension that finds out the person behind an email]] · [link](https://chromewebstore.google.com/detail/mailaccess-who-sent-this/jpjfljhokpccffgajgnmlakkcgmllcmd) · 📅 Wed, 16 Dec 2026 13:10:15 +0000
- [[2026-12-17_radar_Show_HN_QR_Torture_Lab_112_sim|Show HN: QR Torture Lab – 112 simulated QR code stress tests]] · [link](https://threedollarqrcode.com/qr-print-lab/) · 📅 Sat, 12 Dec 2026 17:53:55 +0000