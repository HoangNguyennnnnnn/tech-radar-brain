---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Khả năng "Computer Use" (sử dụng máy tính/điện thoại) của AI Agent đang phát triển mạnh nhờ giao thức MCP (Model Context Protocol) và các công cụ điều khiển giao diện:
- **Google ARTEMIS (Bài 8):** Khung tự động hóa Android biến yêu cầu ngôn ngữ tự nhiên thành luồng công việc tự động trên điện thoại thực. ARTEMIS kết hợp định vị đa phương thức (element index, tọa độ và hình ảnh fallbacks), chạy theo vòng lặp quan sát-hành động nhanh (3–5 giây/bước). Công cụ đạt tỷ lệ thành công >99% trên benchmark AndroidWorld của Google Research và tích hợp giao thức MCP với các IDE như [[Radar — Quản lý tài khoản và API AI|Antigravity]], Claude Code, Windsurf để chụp ảnh màn hình và lấy Logcat.
- **[[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|phone-harness]] (Bài 13):** Công cụ cho phép [[AI Agent]] kết nối và thao tác trực tiếp trên điện thoại di động thực mà không cần jailbreak hay cài đặt ứng dụng trên điện thoại. Hỗ trợ iPhone (thông qua cửa sổ iPhone Mirroring trên Mac) và Android (qua kết nối ADB trên [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], Linux, [[Radar — Hệ điều hành & Tương tác người dùng|Windows]]), hoặc thông qua môi trường [[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|Phone Harness]] Cloud. Agent có thể nhìn màn hình, chạm, gõ phím và đọc kết quả phản hồi.
- **Windows-MCP (Bài 54):** Dự án mã nguồn mở đóng vai trò MCP Server kết nối các mô hình ngôn ngữ lớn với hệ điều hành Windows (từ Windows 7 đến Windows 11). Công cụ cho phép agent thực hiện điều hướng tệp, kiểm soát ứng dụng, thao tác UI và tự động hóa kiểm thử mà không phụ thuộc vào các kỹ thuật Computer Vision truyền thống hay mô hình fine-tune riêng biệt.
---
Lĩnh vực tự động hóa thiết bị bằng [[AI Agent]] có sự chuyển dịch mạnh mẽ sang việc tương tác trực tiếp với giao diện người dùng thực tế:
- **[[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|ARTEMIS]] (Google)**: Chuyển đổi hướng dẫn bằng ngôn ngữ tự nhiên thành chuỗi hành động trên Android. Hệ thống kết hợp định vị đa phương thức (chỉ số phần tử, tọa độ, hình ảnh), hỗ trợ vòng lặp quan sát-hành động phản hồi nhanh (3–5s/bước) và tự khôi phục khi gặp rào cản. ARTEMIS hỗ trợ giao thức MCP để tích hợp vào các IDE như Antigravity, Claude Code, Windsurf nhằm thu thập Logcat và ảnh màn hình phục vụ kiểm thử.
- **Phone Harness**: Cung cấp kỹ năng (skill) giúp AI agent điều khiển điện thoại thông qua tính năng iPhone Mirroring (macOS) hoặc kết nối adb (Android) trên macOS/Linux/Windows. Agent có thể nhìn màn hình, chạm, gõ phím và đọc kết quả để thực hiện các thao tác phức tạp như đặt xe Waymo hay xác thực 2FA.
- **Windows-MCP**: Giải pháp nguồn mở đóng vai trò máy chủ MCP kết nối LLM với hệ điều hành Windows (từ Windows 7 đến 11). Hệ thống không phụ thuộc vào các mô hình thị giác máy tính truyền thống mà cho phép bất kỳ LLM nào thực hiện thao tác duyệt file, mở ứng dụng, điều khiển cửa sổ và kiểm thử QA.
- **[[Radar — Tự động hóa Thiết bị Di động & Hệ điều hành bằng MCP|Phone Harness]] (Bài 5):** Kết nối Claude Code, Codex hoặc các agent khác tới điện thoại di động mà không cần jailbreak hay Xcode. Hỗ trợ iPhone qua tính năng iPhone Mirroring trên Mac, Android qua ADB hoặc qua dịch vụ Phone Harness Cloud. Agent trực tiếp quan sát màn hình, thực hiện các thao tác tap/type để hoàn thành tác vụ (ví dụ đặt xe Waymo).
- **MCP for Blender (Bài 6):** Plugin bên thứ ba (gói PyPI `mcp-for-blender`) giúp kết nối mọi LLM với phần mềm [[Radar — Hệ sinh thái Model Context Protocol (MCP) & Công cụ hỗ trợ AI Agent|Blender]] 3D. Hỗ trợ cài đặt tự động trên [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]]/Linux/[[Radar — Hệ điều hành & Tương tác người dùng|Windows]] và tích hợp liền mạch vào các MCP client phổ biến ([[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]], Cursor, [[Radar — Công cụ phân tích và Thuật ngữ AI Coding|VS Code]], Windsurf,...).
- **Windows-MCP (Bài 45):** Máy chủ MCP dành riêng cho hệ điều hành Windows (từ Windows 7 đến Windows 11). Cho phép agent thực hiện điều hướng tệp, kiểm soát ứng dụng, mô phỏng chuột/bàn phím và tương tác UI mà không phụ thuộc vào các mô hình thị giác máy tính truyền thống. Cán mốc 2 triệu+ người dùng trên Claude Desktop Extensions.

## Nguồn (4)
- [[2026-10-18_radar_googleartemis|google/artemis]] · [link](https://github.com/google/artemis)
- [[2026-10-17_radar_ShawnPanaphone-harness|ShawnPana/phone-harness]] · [link](https://github.com/ShawnPana/phone-harness)
- [[2026-10-10_radar_CursorTouchWindows-MCP|CursorTouch/Windows-MCP]] · [link](https://github.com/CursorTouch/Windows-MCP)
- [[2026-10-17_radar_ahujasidmcp-for-blender|ahujasid/mcp-for-blender]] · [link](https://github.com/ahujasid/mcp-for-blender)