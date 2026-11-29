---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-29'
---

# AI Agent điều khiển thiết bị và ghi lại quy trình công việc — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Agent điều khiển thiết bị và ghi lại quy trình công việc]] · 3 nguồn · 🗓 2026-11-21

## Tổng hợp đầy đủ

Công nghệ [[AI Agent]] điều khiển thiết bị (Computer/Phone Use) tiếp tục có các bước tiến thực dụng. Công cụ Phone Harness cho phép các agent như Claude Code hoặc Codex truy cập điện thoại iOS (thông qua tính năng iPhone Mirroring trên macOS) hoặc Android (qua adb) để thực hiện các thao tác thực tế như mở ứng dụng, tìm kiếm thông tin và đặt dịch vụ mà không cần cài đặt phần mềm lên thiết bị hay bẻ khóa hệ thống.

Đối với môi trường máy tính để bàn, dự án agent-desktop của Vercel Labs cung cấp công cụ CLI và thư viện C đa nền tảng (macOS, Windows, Linux). Bằng cách truy xuất cấu trúc cây accessibility của hệ điều hành dưới dạng JSON chứa các tham chiếu (ref), agent có thể tương tác trực tiếp với phần mềm desktop mà không cần đến kỹ thuật so khớp điểm ảnh (pixel matching).

Ở khía cạnh tạo kỹ năng cho agent, Microsoft giới thiệu Skill Recorder – ứng dụng desktop ghi lại quá trình thao tác màn hình của người dùng (nhấp chuột, chuyển đổi cửa sổ, lệnh terminal, lời thoại). Sản phẩm tích hợp GitHub Copilot SDK để phân tích mục đích và chuyển đổi chuỗi hành động đó thành tệp quy trình `SKILL.md` hoặc quy trình tự động hóa (Automation) có thể tái sử dụng cho các trợ lý Microsoft Autopilots hay Copilot Studio.

---

## Nguồn (3)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)

## Liên quan
- [[Radar — Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent]]
- [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]]
- [[Radar — Khung tương tác Máy tính & Thiết bị thực cho AI Agent]]