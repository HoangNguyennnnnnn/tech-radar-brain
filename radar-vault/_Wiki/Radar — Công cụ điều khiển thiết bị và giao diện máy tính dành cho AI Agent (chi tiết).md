---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-30
---

# Công cụ điều khiển thiết bị và giao diện máy tính dành cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ điều khiển thiết bị và giao diện máy tính dành cho AI Agent]] · 3 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Công nghệ [[AI Agent]] đang mở rộng mạnh mẽ sang khả năng thao tác giao diện thực tế (Computer Use / Phone Use):
- **Phone Harness**: Giúp [[AI Agent]] thao tác trên điện thoại thật bằng cách nhận diện văn bản và gửi lệnh vuốt/chạm/gõ. Hỗ trợ iPhone thông qua ứng dụng iPhone Mirroring trên macOS 15+ (iOS 18+) và Android qua ADB trên macOS/Linux/Windows. Dự án cũng cung cấp hạ tầng cloud điện thoại ảo hóa với số điện thoại thật và xác thực 2FA.
- **agent-desktop (Vercel Labs)**: Giải pháp CLI và thư viện C đa nền tảng (macOS, Windows, Linux) đọc giao diện ứng dụng dưới dạng cây truy cập (accessibility tree) và trả về định dạng JSON với các mã định danh (`ref`). Agent thực hiện hành động thông qua `ref` mà không cần khớp pixel (pixel matching), duy trì dữ liệu nhạy cảm cục bộ.
- **Skill Recorder (Microsoft)**: Ứng dụng ghi màn hình và thao tác chuột/bàn phím, sử dụng GitHub Copilot CLI để phân tích ý định (intent) và quy trình thực hiện. Sau đó, công cụ tạo ra tệp kỹ năng chuẩn `SKILL.md` hoặc quy trình tự động hóa (Automation) tương thích với Copilot Studio, Microsoft Copilot Cowork và Scout.

---

## Nguồn (3)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)