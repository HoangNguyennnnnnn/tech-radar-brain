---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-09-14'
---

# Công cụ OSINT và Kiểm thử Bảo mật Tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ OSINT và Kiểm thử Bảo mật Tự động]] · 4 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Thu thập thông tin nguồn mở (OSINT)**: `maigret` (yêu cầu Python 3.10+) quét nhanh các trang web (mặc định quét 500 trang có lưu lượng truy cập cao nhất) để tìm kiếm tài khoản trùng tên người dùng và hỗ trợ tạo hồ sơ bằng AI. `holehe` hoạt động trên Python 3, cho phép chạy qua CLI hoặc tích hợp trực tiếp vào các ứng dụng Python khác để xác minh email đăng ký.
- **Kiểm thử xâm nhập tự động**: `Shannon` (phát triển bởi [[Radar — Công cụ OSINT & Kiểm thử Bảo mật Tự động|Keygraph]]) phân tích mã nguồn của ứng dụng web để tìm đường tấn công, sau đó sử dụng tự động hóa trình duyệt và công cụ dòng lệnh để thực hiện các cuộc tấn công thử nghiệm (exploits). Báo cáo cuối cùng chỉ bao gồm các lỗ hổng có bằng chứng thực nghiệm (proof-of-concept) hoạt động được, đảm bảo không có cảnh báo giả.

## Nguồn (4)
- [[2026-08-15_radar_vercel-labsdeepsec|vercel-labs/deepsec]] · [link](https://github.com/vercel-labs/deepsec)
- [[2026-08-14_radar_megadoseholehe|megadose/holehe]] · [link](https://github.com/megadose/holehe)
- [[2026-08-14_radar_soxojmaigret|soxoj/maigret]] · [link](https://github.com/soxoj/maigret)
- [[2026-08-14_radar_KeygraphHQshannon|KeygraphHQ/shannon]] · [link](https://github.com/KeygraphHQ/shannon)

## Liên quan
- [[Radar — An ninh mạng, OSINT & Quản trị Hệ thống (Cybersecurity, OSINT & System Admin)]]
- [[Radar — Công cụ OSINT và Điều tra thông tin]]