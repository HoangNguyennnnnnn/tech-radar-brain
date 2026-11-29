---
type: note
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-11-29'
---

# Cổng kết nối API AI và tối ưu hóa chi phí Token — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cổng kết nối API AI và tối ưu hóa chi phí Token]] · 4 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Tận dụng tài nguyên miễn phí quy mô lớn**:
  - `OmniRoute` (36) là cổng kết nối AI miễn phí (giấy phép MIT) gộp các gói miễn phí của 42 nhóm nhà cung cấp (495 mô hình) để cung cấp khoảng 1.51 tỷ token miễn phí mỗi tháng. Dự án tích hợp các thuật toán nén RTK+Caveman giúp tiết kiệm 15-95% lượng token, đồng thời hỗ trợ tự động chuyển đổi dự phòng khi một nhà cung cấp bị giới hạn băng thông (rate limit).
  - `FreeLLMAPI` (49) hoạt động như một proxy tương thích OpenAI, gộp các gói miễn phí của 28 nhà cung cấp LLM (358 endpoint miễn phí) để cung cấp tới ~4 tỷ token/tháng. Hệ thống tự động định tuyến yêu cầu đến mô hình tối ưu nhất và mã hóa khóa bảo mật của người dùng.
  - `Free Claude Code (FCC)` (44) cho phép sử dụng Claude Code, Codex, Pi, OpenCode miễn phí thông qua 49 nhà cung cấp thân thiện với Điều khoản dịch vụ (ToS), cung cấp hơn 1.3 tỷ token miễn phí mỗi tháng và tích hợp bộ lọc RTK để giảm token đầu ra terminal.
- **Phân phối và chia sẻ hạn mức**:
  - `Sub2API` (21) là dịch vụ trung chuyển mã nguồn mở một điểm dừng (one-stop), cho phép gộp chung các tài khoản đăng ký trả phí của Claude, OpenAI, Gemini, Grok để chia sẻ và phân bổ hạn mức sử dụng nhằm tối ưu hóa chi phí.

## Nguồn (4)
- [[2026-08-23_radar_Wei-Shawsub2api|Wei-Shaw/sub2api]] · [link](https://github.com/Wei-Shaw/sub2api)
- [[2026-08-22_radar_diegosouzapwOmniRoute|diegosouzapw/OmniRoute]] · [link](https://github.com/diegosouzapw/OmniRoute)
- [[2026-08-22_radar_Alishahryar1free-claude-code|Alishahryar1/free-claude-code]] · [link](https://github.com/Alishahryar1/free-claude-code)
- [[2026-08-21_radar_tashfeenahmedfreellmapi|tashfeenahmed/freellmapi]] · [link](https://github.com/tashfeenahmed/freellmapi)

## Liên quan
- [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI]]
- [[Radar — Bộ Kỹ năng (Skills), Bộ nhớ chung & Quản lý Cổng API cho Đại lý AI]]