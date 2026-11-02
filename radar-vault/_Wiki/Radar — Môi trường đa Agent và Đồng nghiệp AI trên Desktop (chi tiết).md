---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-02
---

# Môi trường đa Agent và Đồng nghiệp AI trên Desktop — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop]] · 5 nguồn · 🗓 2026-11-02

## Tổng hợp đầy đủ

Các dự án phần mềm desktop mã nguồn mở đang chuyển hướng mạnh mẽ sang mô hình điều phối nhiều [[AI Agent]] (multi-agent) hoạt động như những "đồng nghiệp AI" cục bộ trên máy tính cá nhân hoặc máy chủ riêng:
- **[[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop|Orkas]]** (Bài 5): Đạt chuẩn mã nguồn mở MIT, hoạt động local-first trên macOS và Windows. Hệ thống gồm một Agent Chỉ huy (Commander) phân rã mục tiêu thành to-dos và phối hợp 16 Agent chuyên gia tích hợp sẵn cùng các công cụ như Claude Code, Codex, OpenCode, OpenClaw, Hermes. Ứng dụng hỗ trợ lập lịch tự động hóa (giờ/ngày/tuần/tháng) và lưu giữ bộ nhớ theo từng dự án.
- **OpenMausBot** (Bài 10): Dự án mã nguồn mở thay thế cho Grok Bot, Meta Muse hay Manus Cue. Mỗi bot ở thanh bên là một Agent thực sự (chạy Claude hoặc Codex cục bộ bên dưới) có cá tính, mô hình, máy tính đám mây và ứng dụng kết nối riêng.
- **OpenBot (Nightly Labs)** (Bài 24): Không gian làm việc desktop local-first hỗ trợ Codex, Claude Code, Grok, OpenCode, Gemini, Cursor CLI và Cline CLI thông qua ACP. Mỗi Agent được cấp không gian làm việc, hàng chờ nhiệm vụ cục bộ, trình duyệt nhúng và khả năng giao tiếp inter-agent.
- **Open Duet** (Bài 44): Nền tảng tự host tạo các đồng nghiệp AI có tên gọi, hướng dẫn, bộ nhớ và môi trường làm việc riêng. Hỗ trợ mô hình Agent trưởng nhóm (lead agent) phân công việc cho các Agent chuyên gia hoặc làm việc trong phòng chat chung.
- **OpenBot (CopilotKit)** (Bài 54): Mẫu hạ tầng cho phép doanh nghiệp tự host đội ngũ đồng nghiệp AI dựa trên khung AG-UI. Mỗi Agent sở hữu một máy tính ảo riêng gồm trình duyệt, tệp tin và công cụ được cấp quyền, với mọi thao tác đều được ghi lại và cần sự phê duyệt của con người.

---

## Nguồn (5)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)
- [[2026-10-24_radar_CopilotKitOpenBot|CopilotKit/OpenBot]] · [link](https://github.com/CopilotKit/OpenBot)