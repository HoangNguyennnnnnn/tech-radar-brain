---
aliases:
- Phone Harness
- Agent Desktop
- Harvey
- PaperOrchestra
- Home Assistant MCP
- agent-desktop
- Skill Recorder
- Computer Use
- Accessibility Tree
- GitHub Copilot SDK
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: '2026-12-27'
---

# Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn

> 📈 Xu hướng · 6 nguồn · 🗓 🔄 Cập nhật 2026-12-03

## Điểm chính

- Công nghệ cho phép [[AI Agent]] đọc, thao tác màn hình máy tính và điện thoại di động phát triển nhanh chóng.
- Phone Harness cho phép agent điều khiển iPhone/Android thực tế qua iPhone Mirroring hoặc ADB mà không cần root/jailbreak.
- Vercel Labs ra mắt agent-desktop sử dụng Accessibility Tree của hệ điều hành thay vì khớp pixel ảnh.
- Microsoft ra mắt Skill Recorder ghi lại thao tác màn hình để chuyển thành kỹ năng tái sử dụng cho Copilot.
- Khả năng "Computer Use" và điều khiển thiết bị di động đang chuyển từ thử nghiệm sang các công cụ điều khiển giao diện thực tế.
- Phone Harness cho phép agent thao tác trên điện thoại iOS/Android thật (cuộn, chạm, đọc màn hình) thông qua kết nối ADB hoặc iPhone Mirroring mà không cần jailbreak.
- agent-desktop cung cấp CLI và thư viện C truy xuất cây trợ năng (Accessibility Tree) của hệ điều hành, bỏ qua bước nhận diện điểm ảnh (pixel matching).
- Skill Recorder của Microsoft ghi lại thao tác màn hình của người dùng và chuyển đổi thành quy trình Skill/Automation tái sử dụng cho các Copilot Autopilot.
- Phát triển các công cụ cho phép [[AI Agent]] tương tác trực tiếp với giao diện máy tính và điện thoại thông minh.
- Phone Harness hỗ trợ [[AI Agent]] điều khiển điện thoại thật (iOS/Android) qua thao tác cuộn, chạm, gõ phím mà không cần bẻ khóa hay cài phần mềm trên điện thoại.
- agent-desktop cung cấp giao diện CLI/C trên macOS, Windows và Linux giúp agent đọc cấu trúc cây hỗ trợ truy cập ([[Radar — Agent AI và Tự động hoá Quy trình Công việc|accessibility tree]]) của OS để thao tác ứng dụng.
- Skill Recorder của Microsoft ghi lại hành động của người dùng trên màn hình và tự động chuyển thành quy trình Skill/Automation tái sử dụng cho agent.
- Khung điều khiển thiết bị thực không cần bẻ khóa (jailbreak) hay cài app trên điện thoại (Phone Harness).
- Công cụ CLI chuyển đổi giao diện hệ điều hành máy tính thành dạng [[Radar — Agent AI và Tự động hoá Quy trình Công việc|Accessibility Tree]] định dạng [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]] cho agent tương tác trực tiếp (agent-desktop).
- Ứng dụng ghi lại thao tác màn hình để tự động chuyển thành quy trình/kỹ năng (Skill) cho AI (Skill Recorder).
- Hỗ trợ đa nền tảng gồm [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], [[Radar — Hệ điều hành & Tương tác người dùng|Windows]], Linux, [[Radar — Giải pháp Ký Tài liệu Mở & Kiểm tra Tuân thủ Cửa hàng Ứng dụng|iOS]] và [[Radar — Trợ lý AI Instinct mở rộng trên Ứng dụng Nhắn tin|Android]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn (chi tiết)|Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn — chi tiết]]

## Nguồn (6)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)

## Liên quan
- [[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop]]
- [[Radar — Kỹ năng (Skill) & Tự động hóa Thiết bị dành cho AI Agent]]
- [[Radar — Công cụ điều khiển phần cứng & Robot]]
- [[Radar — Công cụ hỗ trợ lập trình & Tự động hóa quy trình]]
- [[Radar — Giao diện điều khiển & Nền tảng quản lý AI Agent (chi tiết)]]