---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-27
---

# Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent]] · 3 nguồn · 🗓 2026-11-27

## Tổng hợp đầy đủ

- **Phone Harness (Bài 3):** Giải pháp kết nối các agent như Claude Code, Codex điều khiển điện thoại thông minh thực tế. Thao tác cuộn, nhấn, nhập liệu và đọc màn hình được thực hiện thông qua iPhone Mirroring (macOS) hoặc adb (Android), không can thiệp hệ thống thiết bị.
- **agent-desktop (Bài 19):** Công cụ CLI và thư viện C dành cho macOS, Windows và Linux cho phép [[AI Agent]] đọc và vận hành ứng dụng desktop thông qua cây cấu trúc Accessibility (hỗ trợ tiếp cận) của hệ điều hành. Mỗi phần tử giao diện được gán một mã tham chiếu (ref) dạng JSON, giúp agent tương tác chính xác mà không cần dùng kỹ thuật so khớp pixel.
- **Harvey (Bài 49):** [[AI Agent]] bán hàng vận hành tự động trong quy trình tìm kiếm khách hàng triển vọng, viết email tiếp cận cá nhân hóa, phản hồi thắc mắc và đặt lịch hẹn. Hệ thống sử dụng trực tiếp tài khoản đăng ký Claude Pro/Max hoặc ChatGPT qua CLI tương ứng để thực hiện cuộc gọi mô hình, loại bỏ chi phí tính theo token API.

---

## Nguồn (3)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)