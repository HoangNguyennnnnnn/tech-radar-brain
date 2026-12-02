---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 6
---

# Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]] · 6 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Khả năng tự động hóa tác vụ end-to-end của [[AI Agent]] được mở rộng sang cả hệ điều hành máy tính, thiết bị di động và môi trường nhà thông minh. Đối với thiết bị di động, Phone Harness (Bài 3) hỗ trợ các agent như Claude Code hay Codex cuộn, chạm, nhập dữ liệu trên điện thoại iPhone (qua macOS iPhone Mirroring) hoặc Android (qua ADB) mà không cần can thiệp hệ thống. Ở cấp độ máy tính cá nhân, agent-desktop của Vercel Labs (Bài 19) sử dụng cây truy cập (Accessibility Tree) của macOS/Windows/Linux để đọc và điều khiển phần mềm dạng cấu trúc JSON mà không cần khớp điểm ảnh (pixel matching).
Trong lĩnh vực bán hàng, Harvey (Bài 47) là [[AI Agent]] kinh doanh tự hoạt động, thực hiện việc tìm kiếm khách hàng tiềm năng, soạn thảo email cá nhân hóa và quản lý phản hồi nhằm đặt lịch hẹn. Điểm đặc biệt của Harvey là chạy trực tiếp thông qua tài khoản Claude Pro/Max hoặc ChatGPT Codex sẵn có mà không phát sinh chi phí API.
Trong nghiên cứu khoa học, Google Cloud AI Research giới thiệu PaperOrchestra (Bài 11), khung multi-agent giúp tổng hợp ý tưởng và nhật ký thực nghiệm thành bài báo khoa học chuẩn LaTeX đầy đủ biểu đồ và tổng quan tài liệu. Cuối cùng, hệ sinh thái HA-MCP (Bài 54) kết nối các trợ lý AI thông qua giao thức MCP để điều khiển thiết bị, truy vấn trạng thái và quản lý kịch bản tự động hóa trong Home Assistant.
---
Công nghệ [[AI Agent]] đang mở rộng mạnh mẽ sang khả năng thao tác giao diện thực tế (Computer Use / Phone Use):
- **Phone Harness**: Giúp [[AI Agent]] thao tác trên điện thoại thật bằng cách nhận diện văn bản và gửi lệnh vuốt/chạm/gõ. Hỗ trợ iPhone thông qua ứng dụng iPhone Mirroring trên macOS 15+ (iOS 18+) và Android qua ADB trên macOS/Linux/Windows. Dự án cũng cung cấp hạ tầng cloud điện thoại ảo hóa với số điện thoại thật và xác thực 2FA.
- **agent-desktop (Vercel Labs)**: Giải pháp CLI và thư viện C đa nền tảng (macOS, Windows, Linux) đọc giao diện ứng dụng dưới dạng cây truy cập (accessibility tree) và trả về định dạng JSON với các mã định danh (`ref`). Agent thực hiện hành động thông qua `ref` mà không cần khớp pixel (pixel matching), duy trì dữ liệu nhạy cảm cục bộ.
- **Skill Recorder (Microsoft)**: Ứng dụng ghi màn hình và thao tác chuột/bàn phím, sử dụng GitHub Copilot CLI để phân tích ý định (intent) và quy trình thực hiện. Sau đó, công cụ tạo ra tệp kỹ năng chuẩn `SKILL.md` hoặc quy trình tự động hóa (Automation) tương thích với Copilot Studio, Microsoft Copilot Cowork và Scout.

## Nguồn (6)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
