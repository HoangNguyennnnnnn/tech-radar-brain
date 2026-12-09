---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-07-25
---

# Khung phát triển & Kỹ năng cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung phát triển & Kỹ năng cho AI Agent]] · 10 nguồn · 🗓 2026-07-25

## Tổng hợp đầy đủ

- **Khung phát triển và Quản lý Agent**: `AstrBot` là nền tảng chatbot Agent mã nguồn mở hỗ trợ kết nối đa nền tảng nhắn tin (QQ, WeChat, Telegram, Slack) tích hợp sẵn môi trường [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|sandbox]] an toàn để thực thi mã. Danh sách `awesome-ai-agents` tổng hợp hơn 300 tài nguyên agent nổi bật, nhấn mạnh nhận định của [[Radar — Sự phát triển của các mô hình AI chạy cục bộ|Andrew Ng]] rằng quy trình làm việc dạng agentic (agentic workflow) giúp [[Radar — OpenRouter tự động chuyển hướng endpoint GPT-4 và GPT-3.5 sang các mô hình mới|GPT-3.5]] vượt trội hơn cả [[Radar — OpenRouter tự động chuyển hướng endpoint GPT-4 và GPT-3.5 sang các mô hình mới|GPT-4]] thuần túy.
- **Tối ưu hóa kỹ năng (Skills)**: `SkillOpt` từ Microsoft là bộ tối ưu hóa không gian văn bản giúp huấn luyện các kỹ năng có thể tái sử dụng cho agent thông qua các chỉnh sửa dựa trên quỹ đạo chạy (trajectory-driven) và cổng kiểm định (validation gates). Phiên bản v0.2.0 bổ sung tính năng tự tiến hóa ngoại tuyến ban đêm (SkillOpt-Sleep). `awesome-claude-skills` cung cấp hơn 1000 kỹ năng sản xuất cho phép Claude thực hiện hành động thực tế trên 500+ ứng dụng thông qua Composio.
- **Kỹ năng chuyên ngành**: `text-to-cad` cung cấp thư viện kỹ năng cho agent thiết kế CAD, robot và phần cứng (hỗ trợ xuất file STEP, STL, URDF). `open-seo` là giải pháp thay thế mã nguồn mở cho Semrush/Ahrefs, cung cấp máy chủ MCP để các agent như Claude Code truy cập trực tiếp dữ liệu SEO.
- **Tương tác Người - Máy**: `ego-lite` giải quyết xung đột chiếm quyền điều khiển trình duyệt của các framework tự động hóa cũ bằng cách tạo ra các "Spaces" riêng cho agent chạy tác vụ song song với tab của người dùng nhưng vẫn dùng chung thông tin đăng nhập. `OpenMAIC` (v0.3.1) mang đến mô hình lớp học đa tác nhân, hỗ trợ kéo thả slide trực tiếp, phân tích tài liệu đa định dạng và tích hợp các mô hình mới như GPT-5.6 và Qwen3.7.

## Nguồn (10)
- [[2026-07-25_radar_THU-MAICOpenMAIC|THU-MAIC/OpenMAIC]] · [link](https://github.com/THU-MAIC/OpenMAIC)
- [[2026-07-25_radar_every-appopen-seo|every-app/open-seo]] · [link](https://github.com/every-app/open-seo)
- [[2026-07-25_radar_AstrBotDevsAstrBot|AstrBotDevs/AstrBot]] · [link](https://github.com/AstrBotDevs/AstrBot)
- [[2026-07-25_radar_slavakurilyakawesome-ai-agents|slavakurilyak/awesome-ai-agents]] · [link](https://github.com/slavakurilyak/awesome-ai-agents)
- [[2026-07-25_radar_microsoftSkillOpt|microsoft/SkillOpt]] · [link](https://github.com/microsoft/SkillOpt)
- [[2026-07-25_radar_earthtojaketext-to-cad|earthtojake/text-to-cad]] · [link](https://github.com/earthtojake/text-to-cad)
- [[2026-07-25_radar_ComposioHQawesome-claude-skill|ComposioHQ/awesome-claude-skills]] · [link](https://github.com/ComposioHQ/awesome-claude-skills)
- [[2026-07-25_radar_citrolabsego-lite|citrolabs/ego-lite]] · [link](https://github.com/citrolabs/ego-lite)
- [[2026-07-24_radar_slavakurilyakawesome-ai-agents|slavakurilyak/awesome-ai-agents]] · [link](https://github.com/slavakurilyak/awesome-ai-agents)
- [[2026-07-24_radar_citrolabsego-lite|citrolabs/ego-lite]] · [link](https://github.com/citrolabs/ego-lite)