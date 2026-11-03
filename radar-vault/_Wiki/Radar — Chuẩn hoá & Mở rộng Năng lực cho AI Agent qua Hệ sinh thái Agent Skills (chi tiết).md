---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-11-03
status: draft
source_count: 9
---

# Chuẩn hoá & Mở rộng Năng lực cho AI Agent qua Hệ sinh thái Agent Skills — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuẩn hoá & Mở rộng Năng lực cho AI Agent qua Hệ sinh thái Agent Skills]] · 9 nguồn · 🗓 2026-11-03

## Tổng hợp đầy đủ

Quy chuẩn Agent Skills (`agentskills/agentskills`) đang trở thành định dạng chuẩn để mở rộng năng lực cho các AI coding agent như Claude Code, Cursor, Codex hay OpenCode. Một skill bao gồm file `SKILL.md` đóng gói hướng dẫn thực thi, kịch bản mẫu và tài liệu tham khảo giúp agent vận hành nhất quán.

Trên nền tảng này, nhiều bộ công cụ và kỹ năng chuyên biệt đã được phát hành:
- **Tự động tạo Skill**: `microsoft/skill-recorder` là ứng dụng máy tính ghi lại thao tác màn hình, tiếng nói của người dùng và sử dụng GitHub Copilot SDK để chuyển đổi thành kịch bản thao tác hoặc tệp SKILL.md tái sử dụng.
- **Thiết kế & Giao diện**: `alchaincyf/huashu-design` hỗ trợ tạo mẫu App, web, PPTX chỉnh sửa được và hoạt họa HTML-native trực tiếp qua câu lệnh. `Nutlope/hallmark` từ Together AI là skill thiết kế chống phong cách "AI slop", tích hợp 48 bộ theme chất liệu và linter tự động kiểm tra lỗi giao diện trên trình duyệt thực.
- **Phát triển ứng dụng & Đồ họa**: `expo/skills` cung cấp tri thức chính thức từ Expo giúp agent xây dựng và debug ứng dụng React Native. `firebase/firebase-tools` tích hợp skill hướng dẫn tương tác với Firebase CLI và MCP Server. `scenario-labs/skills` và `higgsfield-ai/skills` mở rộng khả năng tạo hình ảnh, video, mô hình 3D và nhân vật nhất quán thương hiệu. `0x0funky/agent-sprite-forge` chuyển đổi một ảnh master tĩnh thành bộ sprite sheet 2D hoàn chỉnh cho game engine (Godot, Aseprite).

---

## Nguồn (9)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
- [[2026-10-26_radar_firebasefirebase-tools|firebase/firebase-tools]] · [link](https://github.com/firebase/firebase-tools)
- [[2026-10-26_radar_agentskillsagentskills|agentskills/agentskills]] · [link](https://github.com/agentskills/agentskills)
- [[2026-10-26_radar_Nutlopehallmark|Nutlope/hallmark]] · [link](https://github.com/Nutlope/hallmark)
