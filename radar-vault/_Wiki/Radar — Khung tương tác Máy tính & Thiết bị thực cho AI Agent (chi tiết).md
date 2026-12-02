---
type: note
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-12-02'
---

# Khung tương tác Máy tính & Thiết bị thực cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung tương tác Máy tính & Thiết bị thực cho AI Agent]] · 3 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Các công cụ mở rộng khả năng điều khiển thiết bị (Computer/Phone Use) cho [[AI Agent]] đang phát triển mạnh mẽ nhằm thay thế tương tác hình ảnh (pixel matching) bằng dữ liệu cấu trúc:
- **Phone Harness**: Cho phép các AI agent như Claude Code, Codex điều khiển điện thoại iOS (thông qua tính năng iPhone Mirroring trên macOS) hoặc Android (qua giao tiếp adb) từ xa. Agent có thể cuộn, chạm, gõ và đọc màn hình mà không cần cài đặt phần mềm trên thiết bị hay can thiệp hệ thống.
- **agent-desktop**: Công cụ mã nguồn mở từ Vercel Labs hỗ trợ các hệ điều hành macOS, Windows, Linux. Thay vì chụp màn hình và phân tích điểm ảnh, công cụ trích xuất cây truy cập (Accessibility Tree) dưới dạng dữ liệu JSON chứa mã định danh (`ref`) cho từng phần tử giao diện, giúp agent tương tác chính xác trong quy trình khép kín.
- **Skill Recorder**: Ứng dụng máy tính từ Microsoft cho phép người dùng ghi lại một phiên làm việc thực tế (chặt chẽ giữa cú nhấp chuột, chuyển đổi cửa sổ, lệnh terminal và lời thoại). Dựa trên GitHub Copilot CLI, công cụ tự động tái cấu trúc hành động thành các quy trình SKILL.md hoặc kịch bản tự động hóa tái sử dụng cho các trợ lý như Copilot Studio hoặc Microsoft Copilot Cowork.

---

## Nguồn (3)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)

## Liên quan
- [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]]
- [[Radar — Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent]]