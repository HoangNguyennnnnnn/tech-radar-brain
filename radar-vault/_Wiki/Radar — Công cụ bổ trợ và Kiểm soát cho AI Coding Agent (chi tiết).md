---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-06
---

# Công cụ bổ trợ và Kiểm soát cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ bổ trợ và Kiểm soát cho AI Coding Agent]] · 7 nguồn · 🗓 2026-08-06

## Tổng hợp đầy đủ

- **[[Radar — Công cụ bổ trợ và Kiểm soát cho AI Coding Agent|LeanCTX]] (Lean Context):** Là lớp xử lý ngữ cảnh chạy cục bộ dưới dạng file nhị phân Rust. Công cụ này giải quyết vấn đề đọc file lặp đi lặp lại và gửi dữ liệu thô (như git status) làm tiêu tốn token của mô hình. Bằng cách nén dữ liệu và tối ưu hóa bộ nhớ đệm, LeanCTX giúp tiết kiệm 60-90% token, tích hợp sẵn 76 công cụ MCP và hỗ trợ hơn 30 loại agent.
- **Destructive Command Guard (dcg):** Một cơ chế hook hiệu năng cao giúp chặn các lệnh phá hoại hệ thống trước khi chúng được thực thi bởi AI agent. Công cụ này tương thích rộng rãi với Claude Code, [[Radar — Công cụ Lập trình AI và Coding Agents|Codex CLI]], [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI, Cursor, [[Radar — Công cụ phân tích và Thuật ngữ AI Coding|VS Code]] Copilot Chat, và Grok (xAI).
- **[[Radar — Công cụ bổ trợ và Kiểm soát cho AI Coding Agent|Agent Skills]] (bởi Addy Osmani):** Bộ kỹ năng chuẩn kỹ nghệ dành cho [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]] agent với 8 lệnh slash tương ứng với vòng đời phát triển phần mềm: `/spec` (định nghĩa), `/plan` ([[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]]), `/build` (xây dựng), `/test` (kiểm thử), `/review` (đánh giá), `/webperf` (đo hiệu năng web), `/code-simplify` (đơn giản hóa) và `/ship` (triển khai).
- **LoopX:** Nhân trạng thái (state kernel) gọn nhẹ, không phụ thuộc vào runtime của agent, giúp quản lý các vòng lặp hoạt động dài hạn của nhóm AI agent. LoopX lưu trữ mục tiêu, rào cản kiểm soát, danh sách việc cần làm, nhật ký bằng chứng và hạn mức chi tiêu để đảm bảo tiến độ công việc luôn trong tầm kiểm soát của con người.
- **Happy:** Giải pháp client di động (iOS/Android) và web dành cho Claude Code và Codex. Happy sử dụng mã hóa đầu cuối (E2EE) và cho phép người dùng chuyển đổi điều khiển mượt mà giữa máy tính và điện thoại, kèm theo thông báo đẩy khi agent cần cấp quyền hoặc gặp lỗi.
- **Code Puppy:** AI agent viết code mã nguồn mở được tạo ra như một giải pháp thay thế cho các IDE trả phí như Cursor hay Windsurf. Code Puppy tích hợp tùy chọn DBOS để thực thi bền bỉ (durable execution), cho phép phục hồi các phiên chạy dài của agent ngay cả khi bị sập nguồn.
- **Humanizer:** Một kỹ năng di động dưới dạng Markdown giúp loại bỏ các dấu vết văn bản do AI tạo ra, giúp câu từ tự nhiên hơn, có thể chạy trên bất kỳ khung vận hành nào hỗ trợ định dạng SKILL.md hoặc tích hợp trực tiếp vào Claude Code dưới dạng plugin.

---

## Nguồn (7)
- [[2026-08-06_radar_yvgudelean-ctx|yvgude/lean-ctx]] · [link](https://github.com/yvgude/lean-ctx)
- [[2026-08-06_radar_bladerhumanizer|blader/humanizer]] · [link](https://github.com/blader/humanizer)
- [[2026-08-06_radar_mpfaffenbergercode_puppy|mpfaffenberger/code_puppy]] · [link](https://github.com/mpfaffenberger/code_puppy)
- [[2026-08-06_radar_addyosmaniagent-skills|addyosmani/agent-skills]] · [link](https://github.com/addyosmani/agent-skills)
- [[2026-08-06_radar_huangruitengloopx|huangruiteng/loopx]] · [link](https://github.com/huangruiteng/loopx)
- [[2026-08-05_radar_slopushappy|slopus/happy]] · [link](https://github.com/slopus/happy)
- [[2026-08-05_radar_Dicklesworthstonedestructive_c|Dicklesworthstone/destructive_command_guard]] · [link](https://github.com/Dicklesworthstone/destructive_command_guard)