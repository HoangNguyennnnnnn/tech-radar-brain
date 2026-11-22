---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-22
---

# Tiện ích mở rộng & Giao diện quản lý cho Claude Code và Codex — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiện ích mở rộng & Giao diện quản lý cho Claude Code và Codex]] · 9 nguồn · 🗓 2026-09-22

## Tổng hợp đầy đủ

- **Giao diện quản lý**: Codex-X là công cụ đa nền tảng giúp quản lý trực quan các file cấu hình `config.toml`, `auth.json`, theo dõi lượng token tiêu thụ và chuyển đổi linh hoạt giữa các API provider. cc-haha (Claude Code Haha) là một không gian làm việc hoàn chỉnh hỗ trợ chạy đa phiên, duyệt web tích hợp, phê duyệt quyền qua GUI, tích hợp các ứng dụng nhắn tin (WeChat, Feishu, Telegram) và thậm chí cả thú cưng ảo trên desktop.
- **Kết nối dữ liệu & Hệ thống**: `mcp-server-cloudflare` sử dụng giao thức Model Context Protocol (MCP) mới để kết nối các client như Cursor, Claude với tài khoản Cloudflare, cho phép đọc cấu hình và thực hiện thay đổi qua HTTP/SSE không trạng thái. `wx-cli` hoạt động cục bộ trên macOS (yêu cầu tắt SIP để trích xuất khóa qua LLDB), cho phép Agent tìm kiếm lịch sử chat, đăng ký nhận tin nhắn mới theo thời gian thực và tạo báo cáo tự động.
- **Kỹ năng chuyên dụng (Skills)**:
  - *Bảo mật*: Trail of Bits cung cấp các plugin phân tích bảo mật và kiểm thử mã nguồn cho Claude Code và Codex.
  - *Sáng tác*: `chinese-novelist-skill` (v2.0) hỗ trợ viết tiểu thuyết tiếng Trung từ 10-50 chương với hệ thống câu hỏi 3 lớp, bộ nhớ sở thích người dùng, tự động kiểm tra số từ (3000-5000 từ/chương) và tính mạch lạc.
  - *Tài chính & Đời sống*: `tradingview-mcp` kết nối Claude Code với ứng dụng TradingView Desktop cục bộ qua Chrome DevTools Protocol để phân tích biểu đồ và viết Pine Script. `bazi-skill` thu thập thông tin ngày sinh để lập lá số tử vi tứ trụ dựa trên 9 cuốn sách cổ, chạy thông qua script Python tiêu chuẩn.

## Nguồn (9)
- [[2026-09-22_radar_cloudflaremcp-server-cloudflar|cloudflare/mcp-server-cloudflare]] · [link](https://github.com/cloudflare/mcp-server-cloudflare)
- [[2026-09-22_radar_pandorafuturewx-cli|pandorafuture/wx-cli]] · [link](https://github.com/pandorafuture/wx-cli)
- [[2026-09-21_radar_PenglongHuangchinese-novelist-|PenglongHuang/chinese-novelist-skill]] · [link](https://github.com/PenglongHuang/chinese-novelist-skill)
- [[2026-09-21_radar_mcncarlyichen-skills|mcncarl/yichen-skills]] · [link](https://github.com/mcncarl/yichen-skills)
- [[2026-09-20_radar_yynxxxxxCodex-X|yynxxxxx/Codex-X]] · [link](https://github.com/yynxxxxx/Codex-X)
- [[2026-09-20_radar_jinchenma94bazi-skill|jinchenma94/bazi-skill]] · [link](https://github.com/jinchenma94/bazi-skill)
- [[2026-09-20_radar_tradesdontlietradingview-mcp|tradesdontlie/tradingview-mcp]] · [link](https://github.com/tradesdontlie/tradingview-mcp)
- [[2026-09-19_radar_trailofbitsskills|trailofbits/skills]] · [link](https://github.com/trailofbits/skills)
- [[2026-09-20_radar_NanmiCodercc-haha|NanmiCoder/cc-haha]] · [link](https://github.com/NanmiCoder/cc-haha)