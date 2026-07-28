---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-07-28'
---

# Công cụ & Khung phát triển AI Agent cho Lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ & Khung phát triển AI Agent cho Lập trình]] · 12 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

- **Tối ưu hóa token và tài nguyên**: `rtk` là một CLI proxy viết bằng Rust giúp lọc và nén đầu ra của hơn 100 lệnh dev phổ biến (như git diff, cargo test, npm test), giảm 60-90% lượng token tiêu thụ. `jcode` là một harness thế hệ mới tối ưu hóa bộ nhớ RAM vượt trội (chỉ dùng 27.8 MB RAM cho 1 session so với 386.6 MB của Claude Code). `code-review-graph` xây dựng bản đồ cấu trúc mã nguồn bằng Tree-sitter để AI chỉ đọc những phần thay đổi, giảm thiểu lãng phí token khi review code.
- **Quản lý kỹ năng và tối ưu hóa agent**: `SkillOpt` (Microsoft) huấn luyện kỹ năng cho agent thông qua các chỉnh sửa dựa trên quỹ đạo (trajectory-driven), cập nhật có cổng kiểm định (validation-gated) và phát hành phiên bản v0.2.0 với công cụ tự tiến hóa ngoại tuyến ban đêm `SkillOpt-Sleep`. `book-to-skill` chắt lọc sách kỹ thuật thành các quy tắc quyết định và cấu trúc thư mục để agent truy xuất chính xác khi cần, tránh hiện tượng ảo giác. `ayghri/i-have-adhd` là một kỹ năng giúp định dạng đầu ra của Claude Code và Codex ngắn gọn, tập trung vào hành động thay vì giải thích dài dòng. `ComposioHQ/awesome-claude-skills` tổng hợp hơn 1000 kỹ năng thực tế giúp Claude kết nối với hơn 500 ứng dụng.
- **Giao diện và Điều phối song song**: `Orca` cho phép chạy song song nhiều agent (Codex, ClaudeCode, OpenCode, Pi) trên các nhánh Git (worktree) riêng biệt để so sánh kết quả, hỗ trợ điều khiển qua điện thoại di động. `Pi Agent Harness` (earendil-works/pi) cung cấp bộ công cụ lập trình tương tác CLI, trong khi `Pi Web` mang đến giao diện web trực quan để duyệt phiên làm việc, xem trước tệp và cấu hình mô hình. `ai-website-cloner-template` hỗ trợ nhân bản website sang Next.js bằng cách sử dụng các agent lập trình song song. `claude-howto` cung cấp hướng dẫn trực quan bằng ví dụ để làm chủ [[Radar — Framework và Công cụ hỗ trợ Lập trình viên AI (AI Agentic Coding Frameworks &|Claude Code]] từ cơ bản đến nâng cao.

## Nguồn (12)
- [[2026-07-23_radar_virgiliojr94book-to-skill|virgiliojr94/book-to-skill]] · [link](https://github.com/virgiliojr94/book-to-skill)
- [[2026-07-23_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-07-23_radar_tirth8205code-review-graph|tirth8205/code-review-graph]] · [link](https://github.com/tirth8205/code-review-graph)
- [[2026-07-23_radar_microsoftSkillOpt|microsoft/SkillOpt]] · [link](https://github.com/microsoft/SkillOpt)
- [[2026-07-23_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)
- [[2026-07-23_radar_luongnv89claude-howto|luongnv89/claude-howto]] · [link](https://github.com/luongnv89/claude-howto)
- [[2026-07-23_radar_earendil-workspi|earendil-works/pi]] · [link](https://github.com/earendil-works/pi)
- [[2026-07-23_radar_agegrpi-web|agegr/pi-web]] · [link](https://github.com/agegr/pi-web)
- [[2026-07-23_radar_ayghrii-have-adhd|ayghri/i-have-adhd]] · [link](https://github.com/ayghri/i-have-adhd)
- [[2026-07-23_radar_JCodesMoreai-website-cloner-te|JCodesMore/ai-website-cloner-template]] · [link](https://github.com/JCodesMore/ai-website-cloner-template)
- [[2026-07-23_radar_ComposioHQawesome-claude-skill|ComposioHQ/awesome-claude-skills]] · [link](https://github.com/ComposioHQ/awesome-claude-skills)
- [[2026-07-23_radar_1jehuangjcode|1jehuang/jcode]] · [link](https://github.com/1jehuang/jcode)

## Liên quan
- [[Radar — Các công cụ phát triển và tự động hóa hệ thống truyền thống]]
- [[Radar — Quản lý luồng công việc song song và kiểm soát phiên bản cho AI]]
- [[Radar — Framework và Công cụ hỗ trợ Lập trình viên AI (AI Agentic Coding Frameworks &]]