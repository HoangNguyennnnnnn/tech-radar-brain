---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-03
---

# Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ kỹ năng, mở rộng và công cụ nâng cao cho AI Coding Agent]] · 9 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

[[Radar — Hệ sinh thái Công cụ và Hạ tầng Mã nguồn Mở cho DevOps và Kubernetes|Hệ sinh thái công cụ]] hỗ trợ [[Radar — Công cụ lập trình AI, Tiện ích mở rộng & Chợ Plugin|AI Coding Agent]] đang phát triển theo hướng chuyên môn hóa và lưu trữ tri thức dài hạn. Để điều phối nhiều công cụ, CC-Switch CLI (Bài 16) cung cấp giao diện TUI/CLI cho phép chuyển đổi giữa Claude Code, Codex, Gemini CLI và các mô hình khác.
Về mặt chuyên môn hóa ngành, bộ kỹ năng Claude-BugHunter (Bài 15) trang bị cho Claude Code 83 skill bảo mật, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế cho công tác săn lỗi nhận thưởng (bug hunting). Dự án Claude Code Game Studios (Bài 37) mô phỏng cấu trúc một studio game với 49 agent và 74 kỹ năng phân cấp từ đạo diễn đến chuyên viên. Ngoài ra, Expo Skills (Bài 44) cung cấp tri thức chuẩn cho agent phát triển ứng dụng di động trên nền tảng Expo và React Native.
Ở mảng đánh giá và ghi nhận quy trình: mini-swe-agent (Bài 17) chứng minh thiết kế agent tối giản ~100 dòng Python vẫn có thể đạt điểm >74% trên SWE-bench verified. PR Agent (Bài 36) tiếp tục hỗ trợ tự động hóa việc review pull request trên GitHub/GitLab. Microsoft giới thiệu Skill Recorder (Bài 52), ứng dụng ghi lại thao tác màn hình và quy đổi thành SKILL.md tái sử dụng được cho Copilot. Về lưu trữ bộ nhớ, [[Radar — Công cụ quản lý tri thức & Năng suất cá nhân|obsidian-second-brain]] và Crew (Bài 53) cho phép các agent chia sẻ nhật ký công việc và bộ nhớ dài hạn dưới dạng các tệp Markdown trong Obsidian Vault. Đồng thời, AI Engineering Hub (Bài 31) tổng hợp hơn 93 dự án thực hành giúp kỹ sư nâng cao năng lực làm việc với RAG, LLM và Agent.
---
Hệ sinh thái hỗ trợ lập trình bằng AI ghi nhận sự gia tăng của các agent tối giản và gói kỹ năng mở rộng. Nổi bật là mini-swe-agent từ nhóm nghiên cứu đằng sau SWE-bench, cung cấp một agent giải quyết sự cố GitHub chỉ với hơn 100 dòng mã Python cốt lõi nhưng vẫn đạt kết quả >74% trên SWE-bench verified. Để dễ dàng chuyển đổi giữa các công cụ CLI, CC-Switch CLI cung cấp giao diện TUI/CLI cho phép quản lý Claude Code, Codex, Gemini CLI, Hermes, OpenClaw và hỗ trợ đồng bộ hóa WebDAV.
Các bộ kỹ năng định dạng chuẩn Agent Skills đang được mở rộng cho nhiều lĩnh vực:
- **Bảo mật & Red Team:** Claude-BugHunter trang bị cho Claude Code 83 kỹ năng, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế để hỗ trợ tìm lỗi bảo mật.
- **Xem xét mã nguồn (Code Review):** PR-Agent là dự án mã nguồn mở hỗ trợ tự động đánh giá Pull Request trên các nền tảng Git.
- **Phát triển ứng dụng:** Expo Skills cung cấp tri thức chuyên sâu về Expo/React Native giúp agent thực hiện việc xây dựng, nâng cấp và tinh chỉnh ứng dụng di động đúng quy chuẩn.
- **Nguồn học tập:** AI Engineering Hub tổng hợp hơn 93 dự án thực tế về LLM, RAG và Agent dành cho lập trình viên.
Về mặt bộ nhớ dài hạn, dự án obsidian-second-brain giới thiệu tính năng Crew, cho phép nhiều agent khác nhau như Claude Code, Codex, Cursor và Grok Bot ghi chép và chia sẻ chung nhật ký làm việc (logbook) ngay trong kho lưu trữ Markdown của ứng dụng Obsidian.
Hệ sinh thái công cụ hỗ trợ phát triển phần mềm bằng AI được tinh gọn và chuyên môn hóa:
- **mini-swe-agent**: Dự án từ nhóm nghiên cứu Princeton & Stanford đơn giản hóa tối đa cấu trúc của SWE-agent. Chỉ với 100 dòng code chính cho Agent class, công cụ đạt hiệu năng cao trên SWE-bench, tương thích với hầu hết các mô hình qua LiteLLM và hỗ trợ các môi trường Docker, Singularity, Bubblewrap.
- **CC-Switch CLI**: Công cụ giao diện dòng lệnh tương tác (TUI/CLI) giúp lập trình viên chuyển đổi các nhà cung cấp API, đồng bộ hóa cấu hình qua WebDAV và quản lý danh tính nhiều AI CLI cùng lúc.
- **Claude Code Game Studios**: Thiết lập mô hình phân cấp làm game gồm các Đạo diễn (Director), Trưởng bộ phận (Lead) và Chuyên viên (Specialist), thiết lập quy trình duyệt chất lượng (quality gate) và chặn việc mã hóa cứng (hardcoding) dữ liệu.
- **Expo Skills**: Bộ kỹ năng chính thức từ Expo giúp [[AI Agent]] nắm vững quy trình build, deploy, upgrade và debug ứng dụng React Native / Expo, sử dụng qua `npx skills` hoặc plugin Claude Code.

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