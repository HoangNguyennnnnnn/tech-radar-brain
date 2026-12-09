---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-07
---

# AI Agent Chuyên biệt cho Thiết kế, Game, Bán hàng & Tự động hóa Dịch vụ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI Agent Chuyên biệt cho Thiết kế, Game, Bán hàng & Tự động hóa Dịch vụ]] · 12 nguồn · 🗓 2026-12-07

## Tổng hợp đầy đủ

Các đại lý AI đang chuyển dịch từ trợ lý tổng quát sang các gói chuyên môn hóa cao, hướng tới việc chuẩn hóa năng lực (như chuẩn "Agent Skill" dựa trên tệp `SKILL.md` hỗ trợ đa nền tảng Claude Code, Cursor, Codex):

- **Chuẩn hóa & Kiến trúc Agent:** *icm-architect* thực thi phương pháp luận ICM, thay thế mã điều phối phức tạp bằng cấu trúc thư mục được đánh số để quản lý trạng thái của agent.
- **Nghiên cứu khoa học & Viết lách:** *PaperOrchestra* ([[Radar — Nền tảng Huấn luyện AI & Tự động hoá Viết Báo cáo Khoa học|Google Cloud AI Research]]) phối hợp nhiều đại lý chuyên trách (Outline, Literature Review, Section Writing, Plotting) để tổng hợp tài liệu, vẽ đồ thị và xuất ra bản thảo LaTeX sẵn sàng nộp cho các hội nghị.
- **Phát triển Game & Đồ họa 2D/3D:** *Claude Code Game Studios* thiết lập hệ thống 49 đại lý và 74 kỹ năng mô phỏng cấu trúc một studio game thực tế (Đạo diễn, Trưởng bộ phận, Chuyên viên); *Agent Sprite Forge* biến 1 hình ảnh tĩnh thành bộ sprite 2D hoàn chỉnh cho game (Godot, Aseprite) với hoạt ảnh di chuyển, tấn công được khớp thời gian tự động; *Scenario Agent Skills* cung cấp bộ kỹ năng tạo tài liệu 2D/3D, video, âm thanh và điều khiển trực tiếp phần mềm chuyên dụng như Blender, Maya, Unreal Engine, Unity.
- **Thiết kế & UI/UX:** *Huashu Design 3.0* cho phép đại lý tạo nguyên mẫu App, trang web HTML, slide PPTX hay infographic đạt chuẩn thương mại từ câu lệnh; *Doop* cung cấp canvas thiết kế đa người chơi mã nguồn mở hỗ trợ cả người và [[AI Agent]] (qua MCP server) cùng chỉnh sửa thời gian thực; *[[Radar — AI Agent Chuyên biệt cho Thiết kế, Game, Bán hàng & Tự động hóa Dịch vụ|ui-ux-pro-max-skill]]* (nâng cấp phiên bản 2.0) giúp agent tự phân tích yêu cầu và xuất ra [[Radar — AI Tạo Nội dung và Thiết kế|design]] system hoàn chỉnh.
- **Giáo dục & Đào tạo:** *[[Radar — AI Agent Chuyên biệt cho Thiết kế, Game, Bán hàng & Tự động hóa Dịch vụ|edu-spec]]* xây dựng bộ kỹ năng quản lý vòng đời môn học, giúp agent soạn giáo trình và bài tập dựa trên hồ sơ quy chuẩn.
- **Bán hàng, Giao tiếp & [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|Nhà thông minh]]:** 
  - *Harvey* là đại lý bán hàng tự động tìm kiếm khách hàng tiềm năng, viết email [[Radar — AI cho ngôn ngữ ký hiệu — sinh chuyển động và avatar ký hiệu|tiếp cận]] cá nhân hóa và quản lý phản hồi dựa trên tài khoản Claude/Codex có sẵn.
  - *[[Radar — Trợ lý AI desktop cục bộ, ứng dụng bàn làm việc và tự động hóa tác vụ|ha-mcp]]* cho phép đại lý AI điều khiển các thiết bị [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|nhà thông minh]], thực thi kịch bản tự động hóa trong Home Assistant qua cổng MCP.
  - *wechat-selkies* cung cấp môi trường Docker chạy WeChat tích hợp giao diện API để agent thao tác tin nhắn.

## Nguồn (12)
- [[2026-12-07_radar_nextlevelbuilderui-ux-pro-max-|nextlevelbuilder/ui-ux-pro-max-skill]] · [link](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- [[2026-12-04_radar_Specification-Driven_AI_Integr|Specification-Driven AI Integration for the Educational Component Lifecycle: Mapping Spec-Driven Development to AI-Agent Skills for Teachers]] · [link](https://arxiv.org/abs/2612.03603) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-07_radar_nickrunningwechat-selkies|nickrunning/wechat-selkies]] · [link](https://github.com/nickrunning/wechat-selkies)
- [[2026-12-07_radar_RinDigicm-architect|RinDig/icm-architect]] · [link](https://github.com/RinDig/icm-architect)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-04_radar_kgoedeckedoop|kgoedecke/doop]] · [link](https://github.com/kgoedecke/doop)
- [[2026-11-03_radar_scenario-labsskills|scenario-labs/skills]] · [link](https://github.com/scenario-labs/skills)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-02_radar_0x0funkyagent-sprite-forge|0x0funky/agent-sprite-forge]] · [link](https://github.com/0x0funky/agent-sprite-forge)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)
- [[2026-10-28_radar_alchaincyfhuashu-design|alchaincyf/huashu-design]] · [link](https://github.com/alchaincyf/huashu-design)