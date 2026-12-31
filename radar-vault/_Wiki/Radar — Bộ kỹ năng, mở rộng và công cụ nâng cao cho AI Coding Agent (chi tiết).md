---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-31
status: draft
source_count: 23
---

# Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent]] · 23 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

[[Radar — Hệ sinh thái Công cụ và Hạ tầng Mã nguồn Mở cho DevOps và Kubernetes|Hệ sinh thái công cụ]] hỗ trợ [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI Coding Agent]] (đặc biệt là Claude Code, Cursor và Codex) đang phát triển mạnh mẽ theo hướng chuyên môn hóa, chuẩn hóa kỹ năng, mở rộng plugin đa ngành và lưu trữ tri thức dài hạn:

**1. Điều phối, Tối giản & Quản lý Agent:**
- **mini-swe-agent (Bài 17):** Dự án từ nhóm nghiên cứu Princeton & Stanford đơn giản hóa tối đa cấu trúc của SWE-agent. Chỉ với hơn 100 dòng mã Python cốt lõi (`Agent` class), công cụ giải quyết sự cố GitHub này vẫn đạt điểm >74% trên SWE-bench verified, tương thích với hầu hết các mô hình qua LiteLLM và hỗ trợ môi trường Docker, Singularity, Bubblewrap.
- **CC-Switch CLI (Bài 16):** Công cụ giao diện TUI/CLI cho phép chuyển đổi linh hoạt giữa Claude Code, Codex, Gemini CLI, Hermes, OpenClaw; hỗ trợ quản lý danh tính nhiều AI CLI, chuyển đổi nhà cung cấp API và đồng bộ hóa cấu hình qua WebDAV.
- **elemental-agent-skills:** Tối giản hóa hệ điều hành agent, chỉ giữ lại 3 tệp artifacts quản lý cốt lõi (`PRINCIPLES.md`, `GOALS.md`, research docs).

**2. Bộ kỹ năng Chuyên môn hóa & Hệ sinh thái Plugin:**
- **Bảo mật, Red Team & Quyền riêng tư:**
  - **Claude-BugHunter (Bài 15):** Trang bị cho Claude Code 83 kỹ năng bảo mật, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế để hỗ trợ săn lỗi nhận thưởng (bug hunting).
  - **`data-broker-opt-out-skill`:** Tự động hóa quy trình điền form và gửi email gỡ bỏ thông tin cá nhân trên các trang People Search.
- **Phát triển Game, Đồ họa & UI:**
  - **Claude Code Game Studios (Bài 37):** Mô phỏng cấu trúc studio game gồm 49 agent và 74 kỹ năng phân cấp (Đạo diễn/Director, Trưởng bộ phận/Lead, Chuyên viên/Specialist), thiết lập quy trình duyệt chất lượng (quality gate) và chặn mã hóa cứng (hardcoding) dữ liệu.
  - **`gamedev` (Bài 33):** Hỗ trợ agent tự chạy game (Godot/Unity), chụp ảnh màn hình, phân tích tụt FPS/lỗi đồ họa và tinh chỉnh mã nguồn.
  - **`game-mechanics-skill`:** Đóng gói tri thức thiết kế game để agent đề xuất tính năng và tránh các sai lầm phổ biến.
  - **`conceptual-smooth-rigging` (Bài 27):** Hướng dẫn agent dựng hình (rigging) và làm mượt chuyển động nhân vật trong Blender.
  - **`deslop-ui` (Bài 25):** Cung cấp các quy tắc giảm "rác" UI (ít chữ, ít viền, bố cục tối ưu).
  - **`unslop-ui`:** Cung cấp 50 tiêu chí đánh giá UI (loại bỏ toast không cần thiết, nút bấm cạnh tranh, văn bản thổi phồng) để nâng cao chất lượng giao diện do AI tạo ra.
  - **`cinematic-scroll` (Bài 15):** Hỗ trợ agent tạo các trang web có hiệu ứng cuộn mượt mà.
- **Phát triển Ứng dụng:** **Expo Skills (Bài 44)** cung cấp bộ tri thức chuẩn từ Expo giúp [[AI Agent]] nắm vững quy trình xây dựng, nâng cấp (upgrade), tinh chỉnh, deploy và debug ứng dụng di động React Native / Expo, sử dụng qua `npx skills` hoặc plugin Claude Code.
- **Tiếp thị & Nội dung:** **`linkedin-skills` (Bài 7)** tích hợp 12 kỹ năng hỗ trợ viết bài, tương tác bình luận LinkedIn, phân tích feed và loại bỏ văn phong AI, hoạt động theo cơ chế bắt buộc người dùng duyệt trước khi đăng.

**3. Xem xét Mã nguồn, Đảm bảo Chất lượng & Quy trình Lập trình (DX):**
- **PR Agent / PR-Agent (Bài 36):** Dự án mã nguồn mở tự động hóa việc xem xét, đánh giá Pull Request trên các nền tảng Git (GitHub/GitLab).
- **`mcp-compat` (Bài 13):** Kiểm tra các gói Model Context Protocol (MCP), phát hiện lỗi khởi động và các thay đổi breaking change.
- **Skill Recorder (Bài 52):** Ứng dụng từ Microsoft ghi lại thao tác màn hình và quy đổi thành định dạng `SKILL.md` tái sử dụng được cho Copilot.
- **`busy-clawd` (Bài 16):** Hiển thị avatar Clawd hoạt họa trên ứng dụng Claude Desktop để phản ánh trạng thái làm việc thực tế của AI.
- **Quy trình tạo Plugin tự động (Bài 21):** Simon Willison công bố quy trình tạo plugin Datasette (ví dụ `datasette-sparklines`) tự động nhờ sự kết hợp giữa cookiecutter, GitHub Actions và Claude Code.

**4. Bộ nhớ Dài hạn & Nguồn [[Radar — Học tập, lưu trữ web và cộng đồng trên Show HN|học tập]]:**
- **Lưu trữ tri thức dài hạn:** Dự án [[Radar — Công cụ quản lý tri thức & Năng suất cá nhân|obsidian-second-brain]] giới thiệu tính năng **Crew (Bài 53)**, cho phép nhiều agent khác nhau (Claude Code, Codex, Cursor, Grok Bot) cùng ghi chép, chia sẻ nhật ký công việc (logbook) và bộ nhớ dài hạn dưới dạng các tệp Markdown ngay trong kho lưu trữ Obsidian Vault.
- **Nguồn học tập:** **AI Engineering Hub (Bài 31)** tổng hợp hơn 93 dự án thực hành thực tế về LLM, RAG và Agent giúp kỹ sư/lập trình viên nâng cao năng lực làm việc.

## Nguồn (23)
- [[2026-12-31_radar_toyxyzAnime-Character-AI-Guide|toyxyz/Anime-Character-AI-Guide]] · [link](https://github.com/toyxyz/Anime-Character-AI-Guide) · 📅 2026-12-30T08:02:13Z
- [[2026-12-31_radar_luisMDevgame-mechanics-skill|luisMDev/game-mechanics-skill]] · [link](https://github.com/luisMDev/game-mechanics-skill) · 📅 2026-12-30T01:21:27Z
- [[2026-12-31_radar_ghostayamedata-broker-opt-out-|ghostayame/data-broker-opt-out-skill]] · [link](https://github.com/ghostayame/data-broker-opt-out-skill) · 📅 2026-12-29T23:06:48Z
- [[2026-12-31_radar_xraymemoryshroomsmd|xraymemory/shrooms.md]] · [link](https://github.com/xraymemory/shrooms.md) · 📅 2026-12-30T15:46:02Z
- [[2026-12-31_radar_unaunslop-ui|una/unslop-ui]] · [link](https://github.com/una/unslop-ui) · 📅 2026-12-29T16:27:21Z
- [[2026-12-31_radar_frankchu91elemental-agent-skil|frankchu91/elemental-agent-skills]] · [link](https://github.com/frankchu91/elemental-agent-skills) · 📅 2026-12-29T00:56:22Z
- [[2026-12-27_radar_sergebulaevlinkedin-skills|sergebulaev/linkedin-skills]] · [link](https://github.com/sergebulaev/linkedin-skills)
- [[2026-12-27_radar_davynautmcp-compat|davynaut/mcp-compat]] · [link](https://github.com/davynaut/mcp-compat) · 📅 2026-12-25T13:49:27Z
- [[2026-12-27_radar_Motionsites-AIcinematic-scroll|Motionsites-AI/cinematic-scroll]] · [link](https://github.com/Motionsites-AI/cinematic-scroll) · 📅 2026-12-25T04:56:32Z
- [[2026-12-27_radar_samyin999busy-clawd|samyin999/busy-clawd]] · [link](https://github.com/samyin999/busy-clawd) · 📅 2026-12-25T17:10:03Z
- [[2026-12-26_radar_Simon_Willison_details_plugin_|Simon Willison details plugin workflow using GitHub Actions and Claude Code]] · [link](https://digestai.news/story/simon-willison-details-plugin-workflow-using-github-actions-and-claude?utm_source=rss) · 📅 Fri, 25 Dec 2026 11:31:54 GMT
- [[2026-12-27_radar_gwevansskills|gwevans/skills]] · [link](https://github.com/gwevans/skills) · 📅 2026-12-22T23:08:52Z
- [[2026-12-27_radar_gokayfemconceptual-smooth-rigg|gokayfem/conceptual-smooth-rigging]] · [link](https://github.com/gokayfem/conceptual-smooth-rigging) · 📅 2026-12-25T21:45:04Z
- [[2026-12-27_radar_Serion89gamedev|Serion89/gamedev]] · [link](https://github.com/Serion89/gamedev) · 📅 2026-12-25T10:42:43Z
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
