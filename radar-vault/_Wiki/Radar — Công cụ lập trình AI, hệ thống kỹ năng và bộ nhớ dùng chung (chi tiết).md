---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-11-21
status: draft
source_count: 7
---

# Công cụ lập trình AI, hệ thống kỹ năng và bộ nhớ dùng chung — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ lập trình AI, hệ thống kỹ năng và bộ nhớ dùng chung]] · 7 nguồn · 🗓 2026-11-21

## Tổng hợp đầy đủ

Hệ sinh thái hỗ trợ lập trình bằng AI ghi nhận sự gia tăng của các agent tối giản và gói kỹ năng mở rộng. Nổi bật là mini-swe-agent từ nhóm nghiên cứu đằng sau SWE-bench, cung cấp một agent giải quyết sự cố GitHub chỉ với hơn 100 dòng mã Python cốt lõi nhưng vẫn đạt kết quả >74% trên SWE-bench verified. Để dễ dàng chuyển đổi giữa các công cụ CLI, CC-Switch CLI cung cấp giao diện TUI/CLI cho phép quản lý Claude Code, Codex, Gemini CLI, Hermes, OpenClaw và hỗ trợ đồng bộ hóa WebDAV.

Các bộ kỹ năng định dạng chuẩn Agent Skills đang được mở rộng cho nhiều lĩnh vực:
- **Bảo mật & Red Team:** Claude-BugHunter trang bị cho Claude Code 83 kỹ năng, 15 lệnh slash và 681 mẫu báo cáo lỗ hổng thực tế để hỗ trợ tìm lỗi bảo mật.
- **Xem xét mã nguồn (Code Review):** PR-Agent là dự án mã nguồn mở hỗ trợ tự động đánh giá Pull Request trên các nền tảng Git.
- **Phát triển ứng dụng:** Expo Skills cung cấp tri thức chuyên sâu về Expo/React Native giúp agent thực hiện việc xây dựng, nâng cấp và tinh chỉnh ứng dụng di động đúng quy chuẩn.
- **Nguồn học tập:** AI Engineering Hub tổng hợp hơn 93 dự án thực tế về LLM, RAG và Agent dành cho lập trình viên.

Về mặt bộ nhớ dài hạn, dự án obsidian-second-brain giới thiệu tính năng Crew, cho phép nhiều agent khác nhau như Claude Code, Codex, Cursor và Grok Bot ghi chép và chia sẻ chung nhật ký làm việc (logbook) ngay trong kho lưu trữ Markdown của ứng dụng Obsidian.

---

## Nguồn (7)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)
- [[2026-11-21_radar_SWE-agentmini-swe-agent|SWE-agent/mini-swe-agent]] · [link](https://github.com/SWE-agent/mini-swe-agent)
- [[2026-11-21_radar_elementalsoulsClaude-BugHunter|elementalsouls/Claude-BugHunter]] · [link](https://github.com/elementalsouls/Claude-BugHunter)
- [[2026-11-03_radar_patchy631ai-engineering-hub|patchy631/ai-engineering-hub]] · [link](https://github.com/patchy631/ai-engineering-hub)
- [[2026-11-02_radar_The-PR-Agentpr-agent|The-PR-Agent/pr-agent]] · [link](https://github.com/The-PR-Agent/pr-agent)
- [[2026-11-01_radar_exposkills|expo/skills]] · [link](https://github.com/expo/skills)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)
