---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-25'
---

# Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP]] · 3 nguồn · 🗓 2026-10-19

## Tổng hợp đầy đủ

Khả năng "Computer Use" (sử dụng máy tính/điện thoại) của AI Agent đang phát triển mạnh nhờ giao thức MCP (Model Context Protocol) và các công cụ điều khiển giao diện:

- **Google ARTEMIS (Bài 8):** Khung tự động hóa Android biến yêu cầu ngôn ngữ tự nhiên thành luồng công việc tự động trên điện thoại thực. ARTEMIS kết hợp định vị đa phương thức (element index, tọa độ và hình ảnh fallbacks), chạy theo vòng lặp quan sát-hành động nhanh (3–5 giây/bước). Công cụ đạt tỷ lệ thành công >99% trên benchmark AndroidWorld của Google Research và tích hợp giao thức MCP với các IDE như [[Radar — Quản lý tài khoản và API AI|Antigravity]], Claude Code, Windsurf để chụp ảnh màn hình và lấy Logcat.
- **[[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|phone-harness]] (Bài 13):** Công cụ cho phép [[AI Agent]] kết nối và thao tác trực tiếp trên điện thoại di động thực mà không cần jailbreak hay cài đặt ứng dụng trên điện thoại. Hỗ trợ iPhone (thông qua cửa sổ iPhone Mirroring trên Mac) và Android (qua kết nối ADB trên macOS, Linux, Windows), hoặc thông qua môi trường [[Radar — Tự động hóa Hệ điều hành & Thiết bị qua Protocol MCP|Phone Harness]] Cloud. Agent có thể nhìn màn hình, chạm, gõ phím và đọc kết quả phản hồi.
- **Windows-MCP (Bài 54):** Dự án mã nguồn mở đóng vai trò MCP Server kết nối các mô hình ngôn ngữ lớn với hệ điều hành Windows (từ Windows 7 đến Windows 11). Công cụ cho phép agent thực hiện điều hướng tệp, kiểm soát ứng dụng, thao tác UI và tự động hóa kiểm thử mà không phụ thuộc vào các kỹ thuật Computer Vision truyền thống hay mô hình fine-tune riêng biệt.

---

## Nguồn (3)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
- [[2026-10-17_radar_ShawnPanaphone-harness|ShawnPana/phone-harness]] · [link](https://github.com/ShawnPana/phone-harness)
- [[2026-10-10_radar_CursorTouchWindows-MCP|CursorTouch/Windows-MCP]] · [link](https://github.com/CursorTouch/Windows-MCP)

## Liên quan
- [[Radar — Mở Rộng Kỹ Năng (Agent Skills), MCP & Tự Động Hóa Thiết Bị]]
- [[Radar — Trợ lý AI tự động hoá thiết bị & Hệ điều hành (Computer & Mobile Use Agents)]]