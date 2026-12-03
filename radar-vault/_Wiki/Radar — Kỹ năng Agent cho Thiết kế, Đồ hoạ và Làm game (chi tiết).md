---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-03
status: draft
source_count: 8
---

# Kỹ năng Agent cho Thiết kế, Đồ hoạ và Làm game — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ năng Agent cho Thiết kế, Đồ hoạ và Làm game]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Hệ sinh thái kỹ năng mở rộng khả năng của AI coding agent sang các ngành công nghiệp sáng tạo:
- **Claude Code Game Studios**: Biến một phiên làm việc Claude Code thành studio làm game với 49 agent chuyên biệt và 74 kỹ năng, phân cấp từ Giám đốc định hướng, Trưởng bộ phận đến Chuyên viên.
- **Huashu Design 3.0**: Kỹ năng HTML-native (MIT license) tương thích đa agent (Claude Code, Cursor, Codex...), hỗ trợ tạo nguyên mẫu App, slide PPTX chỉnh sửa được, thông tin đồ họa và phim giới thiệu sản phẩm từ câu lệnh ngắn.
- **Doop**: Giải pháp thay thế mã nguồn mở cho Paper.design, tạo canvas thiết kế cho phép con người và AI Agent (qua MCP server) cùng thiết kế thời gian thực trên các khung HTML iframe.
- **Tạo tài nguyên đồ họa & Video**:
  - *Agent Sprite Forge*: Tạo bộ sprite 2D, ảnh động GIF, khung hình hoạt họa game từ 1 ảnh gốc thông qua mã lệnh CLI/Python.
  - *FreeVideo*: Chạy mô hình MiniMax H3 tạo video cục bộ chỉ từ 8GB VRAM và 16GB RAM, hỗ trợ [[AI Agent]] điều khiển quy trình chỉnh sửa trên timeline.
  - *Scenario Skills & Higgsfield AI Skills*: Kết nối agent với công cụ sản xuất đa phương tiện chuyên nghiệp (Blender, Maya, Unreal, Unity) hoặc các mô hình sinh ảnh/video thế hệ mới thông qua giao thức MCP.
  - *DaVinci Resolve MCP*: Cho phép AI điều khiển phần mềm dựng phim DaVinci Resolve Studio qua API Scripting chính thức.
---
Công nghệ sinh tài nguyên đa phương tiện bằng AI đang chuyển hướng mạnh mẽ sang tích hợp trực tiếp vào quy trình làm việc của nhà thiết kế và các agent. Huashu Design 3.0 (Bài 56) cung cấp skill HTML-native giúp Claude Code hay Cursor tạo ra prototype giao diện, PPTX và infographic chất lượng cao dựa trên bộ nhận diện thương hiệu. Tương tự, Doop (Bài 22) là canvas thiết kế mã nguồn mở cho phép người dùng và AI agent (qua MCP) thao tác chung trực tiếp trên các khung hình render HTML.
Trong mảng sản xuất video và hình ảnh, FreeVideo (Bài 18) tích hợp công nghệ Video DeltaNet (VDN), giúp chạy mô hình MiniMax H3 tạo video cục bộ trên GPU máy tính cá nhân với bộ nhớ VRAM tối thiểu 8GB. Trong khi đó, Higgsfield AI Skills (Bài 57) hỗ trợ hơn 30 mô hình sinh ảnh/video và công cụ Virality Predictor để đánh giá độ lan truyền của video quảng cáo.
Đối với ngành game và hậu kỳ đa phương tiện: Agent Sprite Forge (Bài 45) biến một ảnh tĩnh thành bộ sprite sheet 2D hoàn chỉnh cho Godot/Aseprite nhờ công cụ xử lý Python tự động. Scenario Skills (Bài 27) cung cấp bộ kỹ năng điều khiển các phần mềm 3D chuyên nghiệp như Blender, Maya, Unreal Engine và Unity. Cuối cùng, DaVinci Resolve MCP Server (Bài 1) cho phép các trợ lý AI điều khiển phần mềm dựng phim DaVinci Resolve Studio thông qua Scripting API chính thức.

## Nguồn (8)
- [[2026-11-27_radar_samuelgurskydavinci-resolve-mc|samuelgursky/davinci-resolve-mcp]] · [link](https://github.com/samuelgursky/davinci-resolve-mcp)
- [[2026-11-21_radar_FlashML-orgFreeVideo|FlashML-org/FreeVideo]] · [link](https://github.com/FlashML-org/FreeVideo)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)
- [[2026-10-28_radar_higgsfield-aiskills|higgsfield-ai/skills]] · [link](https://github.com/higgsfield-ai/skills)
