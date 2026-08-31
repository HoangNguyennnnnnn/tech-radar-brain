---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-08-31
status: draft
source_count: 14
---

# Hệ sinh thái Agent Skills & Tiện ích mở rộng cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Agent Skills & Tiện ích mở rộng cho AI Coding Agent]] · 14 nguồn · 🗓 2026-08-31

## Tổng hợp đầy đủ

- **Sự phát triển của Agent Skills**: Các AI coding agent (Claude Code, Cursor, Codex, Gemini CLI, v.v.) giờ đây có thể mở rộng tính năng thông qua giao thức Agent Skills. Các kho lưu trữ như `common-skills` của Warp cung cấp các quy trình chuẩn hóa như viết đặc tả sản phẩm (PRODUCT.md, TECH.md) và chẩn đoán lỗi CI.
- **Bảo mật và Kiểm soát**: `destructive_command_guard` (dcg) hoạt động như một hook hiệu năng cao, chặn đứng các lệnh phá hoại hệ thống trước khi AI thực thi. Trong khi đó, `plannotator` cung cấp giao diện trình duyệt cục bộ để người dùng đánh giá, chú thích các kế hoạch và mã nguồn do AI đề xuất trước khi áp dụng.
- **Tối ưu hóa đầu ra và tư duy**: Kỹ năng `i-have-adhd` định hình lại cách AI phản hồi bằng cách loại bỏ các câu thoại thừa thãi, đưa ra các bước hành động được đánh số rõ ràng. `nuwa-skill` (女娲) cho phép "chưng cất" (distill) mô hình tư duy của các nhân vật nổi tiếng như Steve Jobs, Elon Musk, Warren Buffett để phân tích vấn đề.
- **Ứng dụng chuyên biệt**: `webnovel-writer` giải quyết vấn đề "mất trí nhớ" và "ảo giác" của AI khi viết truyện dài tập (lên tới 2 triệu chữ) bằng cách duy trì một hệ thống trạng thái nhất quán. `scientific-agent-skills` biến AI thành một cộng sự khoa học với quyền truy cập vào hơn 100 cơ sở dữ liệu sinh học, hóa học và y học. `graphify` chuyển đổi toàn bộ mã nguồn và tài liệu thành một đồ thị tri thức có thể truy vấn cục bộ thông qua AST parsing mà không cần cơ sở dữ liệu vector.
- **Tích hợp doanh nghiệp và trình duyệt**: Microsoft HVE Core mang đến các agent chuyên biệt và hướng dẫn chuẩn hóa cho GitHub Copilot. `chrome-devtools-mcp` sử dụng giao thức Model Context Protocol (MCP) để cho phép AI agent kiểm tra, gỡ lỗi và tự động hóa các thao tác trên trình duyệt Chrome thông qua Puppeteer.

## Nguồn (14)
- [[2026-08-31_radar_backnotpropplannotator|backnotprop/plannotator]] · [link](https://github.com/backnotprop/plannotator)
- [[2026-08-31_radar_anthropicsclaude-code-action|anthropics/claude-code-action]] · [link](https://github.com/anthropics/claude-code-action)
- [[2026-08-31_radar_Dicklesworthstonedestructive_c|Dicklesworthstone/destructive_command_guard]] · [link](https://github.com/Dicklesworthstone/destructive_command_guard)
- [[2026-08-31_radar_ayghrii-have-adhd|ayghri/i-have-adhd]] · [link](https://github.com/ayghri/i-have-adhd)
- [[2026-08-31_radar_alchaincyfnuwa-skill|alchaincyf/nuwa-skill]] · [link](https://github.com/alchaincyf/nuwa-skill)
- [[2026-08-31_radar_lingfengQAQwebnovel-writer|lingfengQAQ/webnovel-writer]] · [link](https://github.com/lingfengQAQ/webnovel-writer)
- [[2026-08-31_radar_warpdotdevcommon-skills|warpdotdev/common-skills]] · [link](https://github.com/warpdotdev/common-skills)
- [[2026-08-29_radar_microsofthve-core|microsoft/hve-core]] · [link](https://github.com/microsoft/hve-core)
- [[2026-08-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-08-29_radar_cursorplugins|cursor/plugins]] · [link](https://github.com/cursor/plugins)
- [[2026-08-29_radar_K-Dense-AIscientific-agent-ski|K-Dense-AI/scientific-agent-skills]] · [link](https://github.com/K-Dense-AI/scientific-agent-skills)
- [[2026-08-29_radar_Graphify-Labsgraphify|Graphify-Labs/graphify]] · [link](https://github.com/Graphify-Labs/graphify)
- [[2026-08-29_radar_JetBrainsgo-modern-guidelines|JetBrains/go-modern-guidelines]] · [link](https://github.com/JetBrains/go-modern-guidelines)
- [[2026-08-29_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)
