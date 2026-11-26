---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-26
---

# Hệ sinh thái Agent Lập trình & Trợ lý Code — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Agent Lập trình & Trợ lý Code]] · 9 nguồn · 🗓 2026-09-26

## Tổng hợp đầy đủ

Phân tích sự phát triển của các trợ lý lập trình chạy trực tiếp trên [[Radar — Giao diện người dùng & Trải nghiệm (UI-UX cho AI)|terminal]] như [[Radar — Hệ sinh thái Agent Lập trình & Trợ lý Code|Step Code]] (tối ưu hóa token, hỗ trợ xuất bản trang tĩnh StepPage, phân rã tác vụ song song qua subagents) và [[Radar — Hệ sinh thái Agent Lập trình & Trợ lý Code|MiMo Code]] (hệ thống đồng tiến hóa giữa mô hình và agent, hỗ trợ quản lý Git, bộ nhớ dài hạn, tối ưu hóa chi phí bằng cách định tuyến giữa mô hình tiêu chuẩn và flagship). Để quản lý các agent này, Zeron cung cấp một control plane chạy cục bộ, hỗ trợ đồng bộ hóa phiên làm việc giữa nhiều thiết bị (như VPS và laptop). Hệ sinh thái kỹ năng (skills) cũng mở rộng mạnh mẽ với thư viện `claude-skills` chứa hơn 380 kỹ năng cho 13 công cụ lập trình AI khác nhau; `Humanizer-zh` giúp biên tập và tinh chỉnh văn bản tiếng Trung để loại bỏ các diễn đạt rập khuôn của AI; và `yichen-skills` hỗ trợ các nhà sáng tạo nội dung. Spotify cũng tham gia bằng cách phát hành bộ plugin Portal AI cho phép các agent như Claude Code truy cập vào danh mục phần mềm, tài liệu kỹ thuật và chạy chẩn đoán hệ thống thông qua Portal CLI.

---

## Nguồn (9)
- [[2026-09-26_radar_stepfun-aiStep-Code|stepfun-ai/Step-Code]] · [link](https://github.com/stepfun-ai/Step-Code)
- [[2026-09-26_radar_zeronshzeron|zeronsh/zeron]] · [link](https://github.com/zeronsh/zeron)
- [[2026-09-26_radar_alirezarezvaniclaude-skills|alirezarezvani/claude-skills]] · [link](https://github.com/alirezarezvani/claude-skills)
- [[2026-09-26_radar_op7418Humanizer-zh|op7418/Humanizer-zh]] · [link](https://github.com/op7418/Humanizer-zh)
- [[2026-09-25_radar_spotifyportal-ai-plugins|spotify/portal-ai-plugins]] · [link](https://github.com/spotify/portal-ai-plugins)
- [[2026-09-25_radar_XiaomiMiMoMiMo-Code|XiaomiMiMo/MiMo-Code]] · [link](https://github.com/XiaomiMiMo/MiMo-Code)
- [[2026-09-24_radar_Jakubantalikthinking-orbs|Jakubantalik/thinking-orbs]] · [link](https://github.com/Jakubantalik/thinking-orbs)
- [[2026-09-21_radar_mcncarlyichen-skills|mcncarl/yichen-skills]] · [link](https://github.com/mcncarl/yichen-skills)
- [[2026-09-21_radar_PenglongHuangchinese-novelist-|PenglongHuang/chinese-novelist-skill]] · [link](https://github.com/PenglongHuang/chinese-novelist-skill)