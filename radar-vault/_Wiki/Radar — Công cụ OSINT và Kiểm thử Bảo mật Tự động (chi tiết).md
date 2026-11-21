---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-09-19
---

# Công cụ OSINT và Kiểm thử Bảo mật Tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ OSINT và Kiểm thử Bảo mật Tự động]] · 4 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **Thu thập thông tin nguồn mở (OSINT)**: `maigret` (yêu cầu Python 3.10+) quét nhanh các trang web (mặc định quét 500 trang có lưu lượng truy cập cao nhất) để tìm kiếm tài khoản trùng tên người dùng và hỗ trợ tạo hồ sơ bằng AI. `holehe` hoạt động trên Python 3, cho phép chạy qua CLI hoặc tích hợp trực tiếp vào các ứng dụng Python khác để xác minh email đăng ký.
- **Kiểm thử xâm nhập tự động**: `Shannon` (phát triển bởi [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|Keygraph]]) phân tích mã nguồn của ứng dụng web để tìm đường tấn công, sau đó sử dụng tự động hóa trình duyệt và công cụ dòng lệnh để thực hiện các cuộc tấn công thử nghiệm (exploits). Báo cáo cuối cùng chỉ bao gồm các lỗ hổng có bằng chứng thực nghiệm (proof-of-concept) hoạt động được, đảm bảo không có cảnh báo giả.
- **Holehe (Bài 45):** Công cụ OSINT viết bằng Python 3. Khi nhập một địa chỉ email, Holehe sẽ truy vấn hơn 120 trang web phổ biến (như Twitter, Instagram, Imgur) thông qua cơ chế khôi phục mật khẩu để xác định email đó đã được đăng ký tài khoản hay chưa. Quá trình này diễn ra hoàn toàn ẩn danh và không kích hoạt email cảnh báo gửi tới người dùng mục tiêu.
- **Maigret (Bài 51):** Công cụ thu thập thông tin mạnh mẽ dựa trên tên người dùng (username). Maigret kiểm tra sự hiện diện của username trên hơn 3.000 trang web (mặc định quét 500 trang có lưu lượng truy cập cao nhất). Công cụ tự động phân tích nội dung trang web để trích xuất thông tin cá nhân và hỗ trợ tạo hồ sơ chân dung bằng AI (AI profiling).
---

## Nguồn (4)
- [[2026-08-15_radar_vercel-labsdeepsec|vercel-labs/deepsec]] · [link](https://github.com/vercel-labs/deepsec)
- [[2026-08-14_radar_megadoseholehe|megadose/holehe]] · [link](https://github.com/megadose/holehe)
- [[2026-08-14_radar_soxojmaigret|soxoj/maigret]] · [link](https://github.com/soxoj/maigret)
- [[2026-08-14_radar_KeygraphHQshannon|KeygraphHQ/shannon]] · [link](https://github.com/KeygraphHQ/shannon)