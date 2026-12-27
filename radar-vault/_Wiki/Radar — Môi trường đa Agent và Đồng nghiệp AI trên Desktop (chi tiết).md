---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 9
---

# Môi trường đa Agent và Đồng nghiệp AI trên Desktop — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop]] · 9 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các ứng dụng, khung làm việc và dự án phần mềm desktop mã nguồn mở đang chuyển hướng mạnh mẽ sang việc đưa các agent AI mã nguồn (như Claude Code, Codex, DeepSeek Harness, Antigravity, OpenCode, OpenClaw, Hermes...) về vận hành tại hạ tầng cục bộ (local/self-hosted), hoạt động theo mô hình điều phối nhiều [[AI Agent]] (multi-agent) như những "đồng nghiệp AI" trên máy tính cá nhân hoặc máy chủ riêng:

- **[[Radar — Môi trường đa Agent và Đồng nghiệp AI trên Desktop|Orkas]]** (Bài 5): Đạt chuẩn mã nguồn mở MIT, hoạt động local-first trên macOS và Windows. Hệ thống gồm một Agent Chỉ huy (Commander) phân rã mục tiêu thành to-dos và phối hợp 16 Agent chuyên gia tích hợp sẵn cùng các công cụ như Claude Code, Codex, OpenCode, OpenClaw, Hermes. Ứng dụng hỗ trợ lập lịch tự động hóa (giờ/ngày/tuần/tháng) và lưu giữ bộ nhớ theo từng dự án.
- **OpenMausBot** (Bài 10): Dự án mã nguồn mở thay thế cho Grok Bot, Meta Muse hay Manus Cue. Mỗi bot ở thanh bên là một Agent thực sự (chạy Claude hoặc Codex cục bộ bên dưới) có cá tính, mô hình, máy tính đám mây và ứng dụng kết nối riêng.
- **OpenBot (Nightly Labs)** (Bài 24): Không gian làm việc desktop local-first hỗ trợ Codex, Claude Code, Grok, OpenCode, Gemini, Cursor CLI và Cline CLI thông qua ACP. Mỗi Agent được cấp không gian làm việc, hàng chờ nhiệm vụ cục bộ, trình duyệt nhúng và khả năng giao tiếp inter-agent.
- **Open Duet** (Bài 44): Nền tảng tự host tạo các đồng nghiệp AI có tên gọi, hướng dẫn, bộ nhớ và môi trường làm việc riêng. Hỗ trợ mô hình Agent trưởng nhóm (lead agent) phân công việc cho các Agent chuyên gia hoặc làm việc trong phòng chat chung.
- **OpenBot (CopilotKit)** (Bài 54): Mẫu hạ tầng cho phép doanh nghiệp tự host đội ngũ đồng nghiệp AI dựa trên khung AG-UI. Mỗi Agent sở hữu một máy tính ảo riêng gồm trình duyệt, tệp tin và công cụ được cấp quyền, với mọi thao tác đều được ghi lại và cần sự phê duyệt của con người.
- **dsh-Go** (Bài 1): Ứng dụng client đa nền tảng (Android, iOS, HarmonyOS, Windows, macOS, Linux). Chỉ cần nhập API key một lần để dùng chung cho nhiều agent, kết nối máy từ xa qua SSH, thiết lập bảng công việc chung (Agent Hive) và tích hợp tính năng giải trí như phòng Live2D.
- **Offdesk** (Bài 2): Giải pháp mã nguồn mở tự lưu trữ cho phép vận hành cả một đội ngũ AI Agent trên máy tính cá nhân. Các agent phân chia vai trò, lưu giữ bộ nhớ, tự động giao việc cho nhau thông qua các CLI agent cài sẵn (Claude Code, Codex, Antigravity) và xuất tài liệu/bảng biểu cho người dùng kiểm tra trên máy tính hoặc điện thoại.
- **t3os** (Bài 24): Hệ điều hành dạng thử nghiệm (alpha) được thiết kế đặc thù phục vụ các agent AI thực thi tác vụ, hỗ trợ tự động cài đặt và điều khiển máy tính.
- **dsh-TUI** (Bài 37): Plugin giao diện dòng lệnh (TUI) cho DeepSeek Harness giúp tối ưu hiệu năng, hiển thị diff song song, chia bảng làm việc (split workspace), tích hợp chỉ số TPS thời gian thực và cho phép chuyển đổi nhanh giữa các kernel DSH, Claude, Codex bằng lệnh `/kernel`.

## Nguồn (9)
- [[2026-12-27_radar_ccch1mneyyydsh-Go|ccch1mneyyy/dsh-Go]] · [link](https://github.com/ccch1mneyyy/dsh-Go)
- [[2026-12-27_radar_zalifyoffdesk|zalify/offdesk]] · [link](https://github.com/zalify/offdesk)
- [[2026-12-27_radar_pingdotggt3os|pingdotgg/t3os]] · [link](https://github.com/pingdotgg/t3os) · 📅 2026-12-21T09:14:37Z
- [[2026-12-27_radar_ccch1mneyyydsh-TUI|ccch1mneyyy/dsh-TUI]] · [link](https://github.com/ccch1mneyyy/dsh-TUI)
- [[2026-11-02_radar_Orkas-AIOrkas|Orkas-AI/Orkas]] · [link](https://github.com/Orkas-AI/Orkas)
- [[2026-11-01_radar_milind-soniOpenMausBot|milind-soni/OpenMausBot]] · [link](https://github.com/milind-soni/OpenMausBot)
- [[2026-10-27_radar_nightly-labsopenbot|nightly-labs/openbot]] · [link](https://github.com/nightly-labs/openbot)
- [[2026-10-25_radar_Anil-matchaopen-duet|Anil-matcha/open-duet]] · [link](https://github.com/Anil-matcha/open-duet)
- [[2026-10-24_radar_CopilotKitOpenBot|CopilotKit/OpenBot]] · [link](https://github.com/CopilotKit/OpenBot)
