---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-02
---

# Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent]] · 6 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Hạ tầng phần mềm dành cho việc vận hành và [[Radar — Chính sách và Quản lý AI|quản lý AI]] Agent đang phát triển theo hướng chuẩn hóa protocol và tối ưu hóa tài nguyên:
- **CrewAI** (Bài 39): Khung làm việc Python mã nguồn mở cho đa Agent. Cung cấp abstractions cấp cao với Crews (Agent tự trị hợp tác theo vai trò) và Flows (quy trình tự động hóa điều khiển theo sự kiện). Bộ phần mềm doanh nghiệp CrewAI AMP Suite bổ sung khả năng giám sát, tracing và quản trị.
- **HarnessRouter Community Edition** (Bài 23): Hạ tầng tự host thực thi chuẩn Unified [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] Protocol (UHP), biến các [[Radar — Harness và công cụ quanh coding agent (Show HN, Hugging Face)|Agent harness]] như Codex, Claude Code, Hermes, Pi, DeepSeek Harness thành backend cắm-và-chạy. Cho phép chuyển đổi giữa 30 cấu hình harness/mô hình khác nhau qua API tương thích OpenAI Responses để tối ưu chi phí và độ trễ.
- **herdr** (Bài 32): Môi trường thực thi terminal viết bằng Rust. Giữ cho các phiên Agent (Claude Code, Codex, Cursor...) tiếp tục chạy ẩn khi đóng client hoặc ngắt kết nối SSH, hiển thị trạng thái làm việc (working/blocked/idle) và cho phép các Agent gọi lệnh lẫn nhau qua socket API.
- **[[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|pi-subagents]]** (Bài 16): [[Radar — Công cụ lập trình, Tiện ích & Tin tức công nghệ đa dạng|Tiện ích]] mở rộng cho Pi cho phép ủy quyền công việc [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng|bất đồng bộ]] cho các Agent con (subagents) xử lý code review, scouting hay kiểm thử song song.
- **dsh-context & [[Radar — Hạ tầng Điều phối, Định tuyến và Quản lý Bối cảnh Agent|DS Harness Remote]]** (Bài 49, 52): Plugin dành cho DeepSeek Harness. `dsh-context` cung cấp bảng điều khiển trực quan hóa biểu đồ sử dụng token, chi phí, sự tiến triển bối cảnh và quản lý mạng lưới Agent con. `ds-harness-remote` cho phép truy cập và điều khiển từ xa phiên làm việc DeepSeek Harness/CodeX từ PC, Android và Web thông qua mạng P2P mã hóa đầu cuối.

---

## Nguồn (6)
- [[2026-10-28_radar_nicobailonpi-subagents|nicobailon/pi-subagents]] · [link](https://github.com/nicobailon/pi-subagents)
- [[2026-10-28_radar_HarnessRouterharnessrouter|HarnessRouter/harnessrouter]] · [link](https://github.com/HarnessRouter/harnessrouter)
- [[2026-10-26_radar_herdrdevherdr|herdrdev/herdr]] · [link](https://github.com/herdrdev/herdr)
- [[2026-10-26_radar_crewAIInccrewAI|crewAIInc/crewAI]] · [link](https://github.com/crewAIInc/crewAI)
- [[2026-10-25_radar_liguobaods-harness-remote|liguobao/ds-harness-remote]] · [link](https://github.com/liguobao/ds-harness-remote)
- [[2026-10-24_radar_bowenliang123dsh-context|bowenliang123/dsh-context]] · [link](https://github.com/bowenliang123/dsh-context)