---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
updated: '2026-12-02'
status: draft
source_count: 4
---

# Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Phone Harness (Bài 3):** Dự án mở ra giải pháp kết nối các agent như Claude Code, Codex tương tác và điều khiển điện thoại thông minh thực tế. Thao tác cuộn, nhấn, nhập liệu, đọc màn hình và xử lý các tác vụ phức tạp (như đặt xe hay xác thực 2FA) được thực hiện thông qua iPhone Mirroring (macOS) hoặc kết nối ADB (Android) mà không cần can thiệp hệ thống hay cài thêm phần mềm lên điện thoại.
- **agent-desktop (Bài 19):** [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|Công cụ mã nguồn mở]] dạng CLI và thư viện C dành cho macOS, Windows và Linux cho phép [[AI Agent]] đọc và vận hành ứng dụng desktop thông qua cây trợ năng (OS Accessibility Tree) của hệ điều hành. Thay vì chụp ảnh màn hình và đối soát điểm ảnh dễ sai lệch, mỗi phần tử giao diện được gán một mã tham chiếu (ref) dạng dữ liệu cấu trúc JSON, giúp agent tương tác chính xác, nhanh chóng và ổn định mà không cần dùng kỹ thuật so khớp pixel.
- **Harvey (Bài 49):** [[AI Agent]] bán hàng vận hành tự động trong quy trình tìm kiếm khách hàng triển vọng, viết email tiếp cận cá nhân hóa, phản hồi thắc mắc và đặt lịch hẹn. Hệ thống sử dụng trực tiếp tài khoản đăng ký Claude Pro/Max hoặc ChatGPT qua CLI tương ứng để thực hiện cuộc gọi mô hình, loại bỏ chi phí tính theo token API.
- **Skill Recorder:** Ứng dụng desktop do Microsoft phát triển, cho phép người dùng ghi lại phiên làm việc thực tế (gồm nhấp chuột, chuyển đổi cửa sổ, lệnh terminal và lời thuyết minh). Thông qua GitHub Copilot CLI, công cụ tự động phân tích ý định cùng các bước thực hiện để đóng gói thành tệp `SKILL.md` hoặc quy trình tự động hóa (Automation), giúp agent ưu tiên dùng lệnh CLI hoặc API thay vì lặp lại thao tác nhấp chuột UI thủ công.
Công nghệ [[AI Agent]] điều khiển thiết bị (Computer/Phone Use) tiếp tục có các bước tiến thực dụng. Công cụ Phone Harness cho phép các agent như Claude Code hoặc Codex truy cập điện thoại iOS (thông qua tính năng iPhone Mirroring trên macOS) hoặc Android (qua adb) để thực hiện các thao tác thực tế như mở ứng dụng, tìm kiếm thông tin và đặt dịch vụ mà không cần cài đặt phần mềm lên thiết bị hay bẻ khóa hệ thống.
Đối với môi trường máy tính để bàn, dự án agent-desktop của Vercel Labs cung cấp công cụ CLI và thư viện C đa nền tảng (macOS, Windows, Linux). Bằng cách truy xuất cấu trúc cây accessibility của hệ điều hành dưới dạng JSON chứa các tham chiếu (ref), agent có thể tương tác trực tiếp với phần mềm desktop mà không cần đến kỹ thuật so khớp điểm ảnh (pixel matching).
Ở khía cạnh tạo kỹ năng cho agent, Microsoft giới thiệu Skill Recorder – ứng dụng desktop ghi lại quá trình thao tác màn hình của người dùng (nhấp chuột, chuyển đổi cửa sổ, lệnh terminal, lời thoại). Sản phẩm tích hợp GitHub Copilot SDK để phân tích mục đích và chuyển đổi chuỗi hành động đó thành tệp quy trình `SKILL.md` hoặc quy trình tự động hóa (Automation) có thể tái sử dụng cho các trợ lý Microsoft Autopilots hay Copilot Studio.
---

## Nguồn (4)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)

## Liên quan
- [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]]