---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-11-28
---

# Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent]] · 9 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Hệ sinh thái công cụ hỗ trợ [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI Coding Agent]] đang phát triển theo hướng chuyên môn hóa và lưu trữ tri thức dài hạn. Để điều phối nhiều công cụ, CC-Switch CLI (Bài 16) cung cấp giao diện TUI/CLI cho phép chuyển đổi giữa Claude Code, Codex, Gemini CLI và các mô hình khác. 

Về mặt chuyên môn hóa ngành, bộ kỹ năng Claude-BugHunter (Bài 15) trang bị cho Claude Code 83 skill bảo mật, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế cho công tác săn lỗi nhận thưởng (bug hunting). Dự án Claude Code Game Studios (Bài 37) mô phỏng cấu trúc một studio game với 49 agent và 74 kỹ năng phân cấp từ đạo diễn đến chuyên viên. Ngoài ra, Expo Skills (Bài 44) cung cấp tri thức chuẩn cho agent phát triển ứng dụng di động trên nền tảng Expo và React Native.

Ở mảng đánh giá và ghi nhận quy trình: mini-swe-agent (Bài 17) chứng minh thiết kế agent tối giản ~100 dòng Python vẫn có thể đạt điểm >74% trên SWE-bench verified. PR Agent (Bài 36) tiếp tục hỗ trợ tự động hóa việc review pull request trên GitHub/GitLab. Microsoft giới thiệu Skill Recorder (Bài 52), ứng dụng ghi lại thao tác màn hình và quy đổi thành SKILL.md tái sử dụng được cho Copilot. Về lưu trữ bộ nhớ, [[Radar — Ứng dụng Ghi chú AI & Quản trị Tri thức Cá nhân|obsidian-second-brain]] và Crew (Bài 53) cho phép các agent chia sẻ nhật ký công việc và bộ nhớ dài hạn dưới dạng các tệp Markdown trong Obsidian Vault. Đồng thời, AI Engineering Hub (Bài 31) tổng hợp hơn 93 dự án thực hành giúp kỹ sư nâng cao năng lực làm việc với RAG, LLM và Agent.

---

## Nguồn (9)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-02_radar_DonchitosClaude-Code-Game-Stud|Donchitos/Claude-Code-Game-Studios]] · [link](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_microsoftskill-recorder|microsoft/skill-recorder]] · [link](https://github.com/microsoft/skill-recorder)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)