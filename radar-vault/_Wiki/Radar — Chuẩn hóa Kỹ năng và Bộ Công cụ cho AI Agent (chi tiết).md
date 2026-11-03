---
type: note
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-03'
---

# Chuẩn hóa Kỹ năng và Bộ Công cụ cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuẩn hóa Kỹ năng và Bộ Công cụ cho AI Agent]] · 5 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Hệ sinh thái kỹ năng mở mở rộng năng lực xử lý cho các [[AI Agent]] thông qua cấu trúc tiêu chuẩn:
- **Agent Skills Standard** (Bài 36): Định nghĩa chuẩn mở đóng gói tri thức chuyên môn dưới dạng thư mục chứa tệp `SKILL.md` (gồm metadata và hướng dẫn) kèm mã kịch bản, tài liệu tham khảo và mẫu tài nguyên. Cho phép tái sử dụng quy trình trên nhiều hệ thống Agent khác nhau.
- **Expo Skills** (Bài 14): Bộ kỹ năng chính thức từ đội ngũ Expo giúp Agent hiểu rõ kiến thức lập trình app Expo, EAS CLI, React Native, iOS và Android. Cài đặt dễ dàng qua plugin Claude Code/Codex hoặc lệnh `npx skills`.
- **Firebase Agent Skills** (Bài 40): Được tích hợp cùng Firebase CLI và Firebase MCP Server, cung cấp cho Agent kiến thức chuyên biệt về kiến trúc, lệnh CLI và thực hành tốt nhất trên Firebase.
- **Microsoft Skill Recorder** (Bài 18): Ứng dụng desktop ghi lại phiên làm việc màn hình (cú nhấp chuột, chuyển đổi cửa sổ, lệnh terminal, lời thoại) và dùng GitHub Copilot SDK tái cấu trúc thành các bước thực thi. Từ đó xuất ra tệp `SKILL.md` hoặc quy trình tự động hóa tái sử dụng cho Microsoft Autopilots.
- **[[Radar — Chuẩn hóa Kỹ năng và Bộ Công cụ cho AI Agent|Higgsfield AI]] Skills** (Bài 17): Bộ kỹ năng thiết kế trực quan giúp Agent tương tác với hơn 30 mô hình sinh ảnh/video/3D (như Veo, Kling, Flux), huấn luyện nhân vật Soul ID và chấm điểm video truyền thông thông qua Virality Predictor.

---

## Nguồn (5)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-26_radar_agentskillsagentskills|agentskills/agentskills]] · [link](https://github.com/agentskills/agentskills)
- [[2026-10-26_radar_firebasefirebase-tools|firebase/firebase-tools]] · [link](https://github.com/firebase/firebase-tools)

## Liên quan
- [[Radar — Chuẩn hoá & Mở rộng Năng lực cho AI Agent qua Hệ sinh thái Agent Skills]]