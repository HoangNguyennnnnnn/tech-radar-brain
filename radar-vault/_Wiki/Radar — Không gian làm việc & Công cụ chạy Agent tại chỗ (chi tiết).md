---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-20
---

# Không gian làm việc & Công cụ chạy Agent tại chỗ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Không gian làm việc & Công cụ chạy Agent tại chỗ]] · 7 nguồn · 🗓 2026-09-20

## Tổng hợp đầy đủ

- **[[Radar — Không gian làm việc & Công cụ chạy Agent tại chỗ|Claude Code Haha]] ([[Radar — Hệ sinh thái Công cụ và Tiện ích cho Claude Code & Codex|cc-haha]])**: Không gian làm việc desktop ([[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], [[Radar — Hệ điều hành & Tương tác người dùng|Windows]], Linux) hỗ trợ đa phiên, tìm kiếm toàn cục, duyệt trước bằng trình duyệt tích hợp, phê duyệt quyền qua GUI, điều khiển máy tính (Computer Use), tích hợp các kênh nhắn tin (WeChat, Feishu, DingTalk, Telegram, WhatsApp) và chợ kỹ năng.
- **tty7**: Terminal workbench thuần Rust sử dụng nhân VT từ Alacritty và kết xuất GPU qua gpui của Zed. Hiệu suất nhanh gấp 2 lần Alacritty/Ghostty. Hỗ trợ các phiên shell bền bỉ không cần tmux, tự động phát hiện trạng thái của 22 CLI agent, cho phép các agent tự mở pane và giao việc cho nhau.
- **Codex-X**: Công cụ quản lý trực quan cho OpenAI Codex (Desktop/CLI). Giúp quản lý prompt, API bên thứ ba, đồng bộ phiên làm việc theo đường dẫn dự án, quản lý trực quan Skills/MCP và theo dõi xu hướng sử dụng token.
- **WebCodex**: Cho phép các cloud agent như ChatGPT, Claude truy cập trực tiếp vào môi trường phát triển cục bộ của người dùng thông qua Server + Runner và OpenAI Secure Tunnel, giữ mã nguồn an toàn tại máy khách.
- **Coder**: Nền tảng tự lưu trữ (self-hosted) cho môi trường phát triển đám mây (CDE) định nghĩa bằng Terraform, kết nối qua Wireguard. Coder Agents chạy trực tiếp trong mặt phẳng điều khiển (control plane) của hạ tầng doanh nghiệp, không để lộ khóa API trong không gian làm việc.
- **OpenBitFun 1.0.0**: Không gian làm việc agent mã nguồn mở viết bằng Rust, cung cấp 4 chế độ [[Radar — Harness và công cụ quanh coding agent (Show HN, Hugging Face)|Agent Harness]] (Minimal, Standard...) và khả năng điều khiển từ xa chéo thiết bị.
- **Freebuff**: Cung cấp 5 sản phẩm AI miễn phí cho lập trình và nghiên cứu (Desktop, CLI, Web, Cloud, Chat) tích hợp sẵn các mô hình như GLM 5.3 Flash, [[Radar — Kết quả đánh giá mô hình mã nguồn DeepSeek V4.1 Flash|DeepSeek V4.1 Flash]], [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn|GPT-5.6]] Luna.

---

## Nguồn (7)
- [[2026-09-20_radar_NanmiCodercc-haha|NanmiCoder/cc-haha]] · [link](https://github.com/NanmiCoder/cc-haha)
- [[2026-09-20_radar_l0ng-aitty7|l0ng-ai/tty7]] · [link](https://github.com/l0ng-ai/tty7)
- [[2026-09-20_radar_yynxxxxxCodex-X|yynxxxxx/Codex-X]] · [link](https://github.com/yynxxxxx/Codex-X)
- [[2026-09-19_radar_yyjeqhcwebcodex|yyjeqhc/webcodex]] · [link](https://github.com/yyjeqhc/webcodex)
- [[2026-09-19_radar_codercoder|coder/coder]] · [link](https://github.com/coder/coder)
- [[2026-09-19_radar_GCWingOpenBitFun|GCWing/OpenBitFun]] · [link](https://github.com/GCWing/OpenBitFun)
- [[2026-09-19_radar_CodebuffAIfreebuff|CodebuffAI/freebuff]] · [link](https://github.com/CodebuffAI/freebuff)