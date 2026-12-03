---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 12
---

# Bộ Kỹ Năng Agent Skills & Tích Hợp Protocol MCP Cho Tự Động Hóa Chuyên Ngành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ Kỹ Năng Agent Skills & Tích Hợp Protocol MCP Cho Tự Động Hóa Chuyên Ngành]] · 12 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Tích hợp MCP vào ứng dụng:**
  - `davinci-resolve-mcp` (Bài 1) cho phép các trợ lý AI điều khiển DaVinci Resolve Studio qua Scripting API chính thức, đi kèm bảng điều khiển kiểm tra trên trình duyệt local.
  - `ha-mcp` (Bài 54) tích hợp MCP Server vào Home Assistant thông qua HACS, cho phép điều khiển thiết bị thông minh và kịch bản tự động bằng ngôn ngữ tự nhiên.
  - Doop (Bài 22) xây dựng không gian thiết kế mã nguồn mở phối hợp giữa người và AIAgent qua MCP, hỗ trợ các khung hình HTML hiển thị trực tiếp trong sandbox iframe.
- **Hệ sinh thái kỹ năng Agent Skills đóng gói:**
  - Huashu Design 3.0 (Bài 57) cho phép tạo nguyên mẫu App/Web, PPTX, infographic và hoạt họa HTML-native trực tiếp từ một prompt trong agent.
  - Agent Sprite Forge (Bài 43) tạo sprite sheet 2D, ảnh PNG trong suốt và file GIF từ một hình ảnh gốc cho các engine game.
  - Scenario Skills (Bài 26) & Higgsfield Skills (Bài 56) cung cấp kỹ năng tạo hình ảnh, video, âm thanh, tài sản 3D và đánh giá virality cho các agent lập trình.
  - Expo Skills (Bài 47) hỗ trợ [[AI Agent]] xây dựng, nâng cấp và sửa lỗi dự án Expo / React Native.
- **Tự động tạo Kỹ năng & Lưu trữ Bộ nhớ:**
  - Microsoft Skill Recorder (Bài 52) quay lại phiên làm việc trên desktop, sử dụng GitHub Copilot SDK tái cấu trúc thành quy trình từng bước dưới dạng file `SKILL.md` hoặc kịch bản Automation.
  - Obsidian Second Brain / Crew (Bài 53) lưu trữ ký ức bền vững của Claude Code, Codex, Cursor dưới dạng file Markdown trong Obsidian vault hoặc thư mục chung.
  - EdgeEver (Bài 4) giải pháp ghi chú mã nguồn mở thay thế Evernote/Obsidian, tích hợp web clipper, MCP và vận hành miễn phí trên Cloudflare hoặc Docker.
---
Hệ sinh thái kỹ năng cho agent (Agent Skills) đang chứng kiến sự bùng nổ về số lượng lẫn tính ứng dụng chuyên sâu. Dự án Claude-BugHunter tích hợp 82 kỹ năng, 15 lệnh điều khiển và cơ sở dữ liệu từ 681 báo cáo lỗ hổng HackerOne vào Claude Code, chuyển đổi agent thành một chuyên gia kiểm thử an ninh mạng có khả năng tuân thủ phạm vi tấn công và tích hợp trực tiếp với Burp MCP. Trong lĩnh vực sáng tạo nội dung visual, Huashu Design 3.0 cho phép agent tạo ra sản phẩm thiết kế web, prototype ứng dụng di động, bài thuyết trình PPTX và infographic đạt tiêu chuẩn thương mại chỉ từ lệnh văn bản.
Đối với việc tạo tài nguyên đa phương tiện, Higgsfield AI Skills bổ sung khả năng truy xuất hơn 30 mô hình sinh ảnh/video và đánh giá điểm virality của video, trong khi Scenario Skills cung cấp các kỹ năng điều khiển trực tiếp các phần mềm thiết kế DCC như Blender, Maya, ZBrush, Unreal Engine và Unity. Nhằm hỗ trợ quy trình làm việc game, Agent Sprite Forge cho phép tạo ra các bộ nhân vật 2D sprite sheet, ảnh động GIF và bản đồ tích hợp sẵn cơ chế căn chỉnh khớp chuyển động.
Để giải quyết bài toán nhớ ngữ cảnh giữa các phiên làm việc, Obsidian Second Brain cùng công cụ Crew tạo ra không gian lưu trữ nhật ký công việc chung dưới dạng Markdown trong vault Obsidian. Nhờ đó, các AI CLI độc lập như Claude Code, Codex, Cursor và Grok Bot có thể truy xuất chung một "bộ não", hiểu được lịch sử công việc của nhau mà không bị phụ thuộc vào một nền tảng duy nhất. Ngoài ra, Expo chính thức phát hành Expo Skills giúp agent nắm rõ tài liệu, lệnh CLI và giới hạn kỹ thuật của các nền tảng iOS/Android khi xây dựng ứng dụng React Native.

## Nguồn (12)
- [[2026-11-27_radar_samuelgurskydavinci-resolve-mc|samuelgursky/davinci-resolve-mcp]] · [link](https://github.com/samuelgursky/davinci-resolve-mcp)
- [[2026-11-21_radar_tianma-ifedgeever|tianma-if/edgeever]] · [link](https://github.com/tianma-if/edgeever)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
