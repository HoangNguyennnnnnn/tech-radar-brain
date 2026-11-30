---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-11-30'
status: draft
source_count: 6
---

# Ứng dụng Tự động hóa Tác vụ & Trợ lý AI Chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Tự động hóa Tác vụ & Trợ lý AI Chuyên biệt]] · 6 nguồn · 🗓 2026-11-29

## Tổng hợp đầy đủ

Các ứng dụng AI chuyên biệt đang tích hợp sâu vào quy trình làm việc thực tế thông qua các chuẩn giao tiếp mới và mô hình dữ liệu cục bộ. Trong mảng sản xuất video và nhà thông minh, máy chủ davinci-resolve-mcp kết nối AI assistant với Scripting API của DaVinci Resolve Studio, hỗ trợ agent tự động quản lý media, đặt marker review, chỉnh màu Fusion/Fairlight và phân tích clip. Tương tự, ha-mcp tích hợp vào Home Assistant qua HACS, cho phép agent truy vấn trạng thái, vận hành kịch bản và quản lý thiết bị thông minh bằng ngôn ngữ tự nhiên.

Trong lĩnh vực tự động hóa kinh doanh, Harvey ra mắt dưới dạng agent bán hàng tự động chạy vòng lặp trên máy cá nhân. Điểm đặc biệt của Harvey là tận dụng trực tiếp gói đăng ký Claude Pro/Max hoặc ChatGPT Plus/Team thông qua Claude Code và Codex để tìm kiếm khách hàng tiềm năng, viết email lạnh và lên lịch họp mà không phát sinh chi phí gọi API token.

Đối với các công cụ làm việc nhóm và thiết kế, Doop tạo ra môi trường canvas thiết kế đa người chơi mã nguồn mở (thay thế Paper.design), nơi người dùng và AI agent (kết nối qua MCP) cùng chỉnh sửa các khung HTML sandbox theo thời gian thực. Dự án Anarlog mang đến giải pháp ghi chú cuộc họp riêng tư (thay thế Granola): thu âm trực tiếp từ thiết bị, chuyển thành văn bản và lưu trữ trong CSDL SQLite nội cục mà không cần bot tham gia cuộc họp. Cuối cùng, ScanRuler triển khai công cụ đo đạc hình học 3D (fit mặt cầu, hình trụ, đo độ dày thành) và chuyển đổi dữ liệu scan thành tệp CAD STEP ngay trong trình duyệt web mà không để dữ liệu rời khỏi máy tính.

---

## Nguồn (6)
- [[2026-11-27_radar_samuelgurskydavinci-resolve-mc|samuelgursky/davinci-resolve-mcp]] · [link](https://github.com/samuelgursky/davinci-resolve-mcp)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-02_radar_fastreplanarlog|fastrepl/anarlog]] · [link](https://github.com/fastrepl/anarlog)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)

## Liên quan
- [[Radar — Tự động hoá Terminal, Smart Home & Công cụ Hỗ trợ CLI với MCP]]