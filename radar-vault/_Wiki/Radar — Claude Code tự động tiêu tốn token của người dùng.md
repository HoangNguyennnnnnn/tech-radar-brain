---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Claude Code
- Anthropic
- Token
- Phản hồi tự động
updated: '2026-12-23'
status: draft
source_count: 1
---

# Claude Code tự động tiêu tốn token của người dùng

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-07

## Vấn đề

- Công cụ Claude Code tự động tạo bản nháp phản hồi gửi về Anthropic mà không hỏi ý kiến người dùng. · 🗓 2026-12-07
- Hành vi này làm tiêu tốn hạn ngạch token trả phí của chính người sử dụng mà không mang lại giá trị trực tiếp cho tác vụ của họ. · 🗓 2026-12-07

## Điểm chính

- Người dùng phản ánh công cụ Claude Code tự động chạy các tác vụ chuẩn bị phản hồi (feedback drafts) gửi về Anthropic ở chế độ mặc định.
- Quá trình này tiêu tốn trực tiếp lượng token thuộc tài khoản trả phí của người dùng.
- Thao tác diễn ra hoàn toàn tự động, không có câu lệnh yêu cầu (unprompted) từ phía người dùng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Claude Code tự động tiêu tốn token của người dùng (chi tiết)|Claude Code tự động tiêu tốn token của người dùng — chi tiết]]

## Nguồn (1)
- [[2026-12-07_radar_Claude_now_burns_your_own_toke|Claude now burns your own tokens preparing bug reports for Anthropic]] · [link](https://twitter.com/game00dev/status/2129709935953076495) · 📅 Sun, 06 Dec 2026 22:53:09 +0000

## Liên quan
- [[Radar — Làn sóng phản đối chính sách hạn chế nghiên cứu AI của Anthropic]]
- [[Radar — Gói dịch vụ cao cấp Claude Ultra của Anthropic]]
- [[Radar — Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude)]]
- [[Radar — Hệ sinh thái sản phẩm và tranh cãi bảo mật của Anthropic (Claude) (chi tiết)]]