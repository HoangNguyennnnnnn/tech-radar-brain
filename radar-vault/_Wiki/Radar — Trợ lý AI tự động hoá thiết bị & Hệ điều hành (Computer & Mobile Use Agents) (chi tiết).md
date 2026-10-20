---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-10-20
---

# Trợ lý AI tự động hoá thiết bị & Hệ điều hành (Computer & Mobile Use Agents) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trợ lý AI tự động hoá thiết bị & Hệ điều hành (Computer & Mobile Use Agents)]] · 3 nguồn · 🗓 2026-10-20

## Tổng hợp đầy đủ

Lĩnh vực tự động hóa thiết bị bằng [[AI Agent]] có sự chuyển dịch mạnh mẽ sang việc tương tác trực tiếp với giao diện người dùng thực tế:
- **[[Radar — Trợ lý AI tự động hoá thiết bị & Hệ điều hành (Computer & Mobile Use Agents)|ARTEMIS]] (Google)**: Chuyển đổi hướng dẫn bằng ngôn ngữ tự nhiên thành chuỗi hành động trên Android. Hệ thống kết hợp định vị đa phương thức (chỉ số phần tử, tọa độ, hình ảnh), hỗ trợ vòng lặp quan sát-hành động phản hồi nhanh (3–5s/bước) và tự khôi phục khi gặp rào cản. ARTEMIS hỗ trợ giao thức MCP để tích hợp vào các IDE như Antigravity, Claude Code, Windsurf nhằm thu thập Logcat và ảnh màn hình phục vụ kiểm thử.
- **Phone Harness**: Cung cấp kỹ năng (skill) giúp AI agent điều khiển điện thoại thông qua tính năng iPhone Mirroring (macOS) hoặc kết nối adb (Android) trên macOS/Linux/Windows. Agent có thể nhìn màn hình, chạm, gõ phím và đọc kết quả để thực hiện các thao tác phức tạp như đặt xe Waymo hay xác thực 2FA.
- **Windows-MCP**: Giải pháp nguồn mở đóng vai trò máy chủ MCP kết nối LLM với hệ điều hành Windows (từ Windows 7 đến 11). Hệ thống không phụ thuộc vào các mô hình thị giác máy tính truyền thống mà cho phép bất kỳ LLM nào thực hiện thao tác duyệt file, mở ứng dụng, điều khiển cửa sổ và kiểm thử QA.

---

## Nguồn (3)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
- [[2026-10-17_radar_ShawnPanaphone-harness|ShawnPana/phone-harness]] · [link](https://github.com/ShawnPana/phone-harness)
- [[2026-10-10_radar_CursorTouchWindows-MCP|CursorTouch/Windows-MCP]] · [link](https://github.com/CursorTouch/Windows-MCP)