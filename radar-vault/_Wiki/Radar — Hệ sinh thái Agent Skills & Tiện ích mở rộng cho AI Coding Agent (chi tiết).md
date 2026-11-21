---
source_count: 16
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-14'
---

# Hệ sinh thái Agent Skills & Tiện ích mở rộng cho AI Coding Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái Agent Skills & Tiện ích mở rộng cho AI Coding Agent]] · 16 nguồn · 🗓 2026-09-01

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp)

- **Sự phát triển của Agent Skills**: 
  - Các [[Radar — AI hỗ trợ Lập trình và Quản lý Mã nguồn|AI coding]] agent (Claude Code, Cursor, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI, v.v.) giờ đây có thể mở rộng tính năng thông qua giao thức Agent Skills. 
  - Các kho lưu trữ như `common-skills` (thư viện chia sẻ giữa các kho lưu trữ của warpdotdev) cung cấp các quy trình chuẩn hóa như viết đặc tả sản phẩm (PRODUCT.md, TECH.md), tạo PR (Pull Request) và chẩn đoán lỗi CI.
  - **claude-code-action**: GitHub Action chính thức cho phép tích hợp Claude Code vào luồng công việc PR và Issue để tự động sửa lỗi hoặc đánh giá mã nguồn.

- **Bảo mật và Kiểm soát**: 
  - `destructive_command_guard` (dcg): Hoạt động như một màng lọc bảo mật / hook hiệu năng cao, tự động phát hiện và chặn đứng các lệnh phá hoại hệ thống hoặc xóa dữ liệu ngoài ý muốn trước khi AI (như Claude Code, Codex, Gemini CLI, Cursor, v.v.) thực thi. Công cụ hỗ trợ cài đặt dễ dàng qua một dòng lệnh trên Linux, macOS và Windows (WSL).
  - `plannotator`: Cung cấp giao diện trình duyệt cục bộ thay vì đọc các đoạn text dài dòng trong terminal. Người dùng có thể dễ dàng xem trước, đánh giá, chú thích các kế hoạch, tài liệu Markdown, mã nguồn thay đổi (diff) hoặc các artifact HTML do AI đề xuất, đồng thời gửi phản hồi ngược lại Agent chỉ với một cú nhấp chuột trước khi áp dụng.

- **Tối ưu hóa đầu ra và tư duy**: 
  - Kỹ năng `i-have-adhd`: Định hình lại và tối ưu hóa đầu ra của Agent theo phong cách ngắn gọn, đi thẳng vào hành động, loại bỏ các câu thoại thừa thãi và đưa ra các bước hành động được đánh số rõ ràng.
  - `nuwa-skill` (女娲 / Nữ Oa): Cho phép "chưng cất" (distill) mô hình tư duy, DNA diễn đạt và khung nhận thức của các nhân vật nổi tiếng như Steve Jobs, Elon Musk, Warren Buffett, Charlie Munger để áp dụng vào việc phân tích vấn đề thay vì chỉ đóng vai (roleplay) thông thường.

- **Ứng dụng chuyên biệt**: 
  - `webnovel-writer`: Hệ thống chạy trên Claude Code hỗ trợ viết truyện dài tập (lên tới 2 triệu chữ), giải quyết triệt để vấn đề "mất trí nhớ" và "ảo giác" của AI bằng cách duy trì một hệ thống trạng thái nhất quán thông qua chuỗi commit trạng thái, cơ sở dữ liệu RAG và bảng điều khiển trực quan.
  - `scientific-agent-skills`: Biến AI thành một cộng sự khoa học với quyền truy cập vào hơn 100 cơ sở dữ liệu sinh học, hóa học và y học.
  - `graphify`: Chuyển đổi toàn bộ mã nguồn và tài liệu thành một đồ thị tri thức có thể truy vấn cục bộ thông qua AST parsing mà không cần cơ sở dữ liệu vector.
  - `claude-watch`: Giúp Claude phân tích video bằng cách trích xuất khung hình dựa trên sự thay đổi cảnh quay (scene-change) bằng ffmpeg, kết hợp bản dịch Whisper cấp độ từ và tự động lưu vào Obsidian.
  - `patent-disclosure-skill`: Hỗ trợ kỹ sư khai thác điểm sáng chế và tự động soạn thảo tài liệu bàn giao sáng chế (phát minh, giải pháp hữu ích, kiểu dáng công nghiệp) xuất ra file Word/Markdown kèm sơ đồ.

- **Tích hợp doanh nghiệp và trình duyệt**: 
  - Microsoft HVE Core mang đến các agent chuyên biệt và hướng dẫn chuẩn hóa cho GitHub Copilot.
  - `chrome-devtools-mcp`: Sử dụng giao thức Model Context Protocol (MCP) để cho phép AI agent kiểm tra, gỡ lỗi và tự động hóa các thao tác trên trình duyệt Chrome thông qua Puppeteer.

## Nguồn (16)
- [[2026-09-01_radar_taoufik123-collabclaude-watch|taoufik123-collab/claude-watch]] · [link](https://github.com/taoufik123-collab/claude-watch)
- [[2026-09-01_radar_handsomestWeipatent-disclosure|handsomestWei/patent-disclosure-skill]] · [link](https://github.com/handsomestWei/patent-disclosure-skill)
- [[2026-08-31_radar_warpdotdevcommon-skills|warpdotdev/common-skills]] · [link](https://github.com/warpdotdev/common-skills)
- [[2026-08-31_radar_lingfengQAQwebnovel-writer|lingfengQAQ/webnovel-writer]] · [link](https://github.com/lingfengQAQ/webnovel-writer)
- [[2026-08-31_radar_ayghrii-have-adhd|ayghri/i-have-adhd]] · [link](https://github.com/ayghri/i-have-adhd)
- [[2026-08-31_radar_backnotpropplannotator|backnotprop/plannotator]] · [link](https://github.com/backnotprop/plannotator)
- [[2026-08-31_radar_anthropicsclaude-code-action|anthropics/claude-code-action]] · [link](https://github.com/anthropics/claude-code-action)
- [[2026-08-31_radar_Dicklesworthstonedestructive_c|Dicklesworthstone/destructive_command_guard]] · [link](https://github.com/Dicklesworthstone/destructive_command_guard)
- [[2026-08-31_radar_alchaincyfnuwa-skill|alchaincyf/nuwa-skill]] · [link](https://github.com/alchaincyf/nuwa-skill)
- [[2026-08-29_radar_microsofthve-core|microsoft/hve-core]] · [link](https://github.com/microsoft/hve-core)
- [[2026-08-29_radar_mvanhornlast30days-skill|mvanhorn/last30days-skill]] · [link](https://github.com/mvanhorn/last30days-skill)
- [[2026-08-29_radar_cursorplugins|cursor/plugins]] · [link](https://github.com/cursor/plugins)
- [[2026-08-29_radar_K-Dense-AIscientific-agent-ski|K-Dense-AI/scientific-agent-skills]] · [link](https://github.com/K-Dense-AI/scientific-agent-skills)
- [[2026-08-29_radar_Graphify-Labsgraphify|Graphify-Labs/graphify]] · [link](https://github.com/Graphify-Labs/graphify)
- [[2026-08-29_radar_JetBrainsgo-modern-guidelines|JetBrains/go-modern-guidelines]] · [link](https://github.com/JetBrains/go-modern-guidelines)
- [[2026-08-29_radar_ChromeDevToolschrome-devtools-|ChromeDevTools/chrome-devtools-mcp]] · [link](https://github.com/ChromeDevTools/chrome-devtools-mcp)

## Liên quan
- [[Radar — Hệ sinh thái Kỹ năng cho AI Agent (Agent Skills Ecosystem)]]