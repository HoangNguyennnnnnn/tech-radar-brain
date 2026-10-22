---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-22
---

# Tối ưu hóa Context và Token cho AI Coding Agents — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Context và Token cho AI Coding Agents]] · 6 nguồn · 🗓 2026-08-22

## Tổng hợp đầy đủ

- **Vấn đề context và chi phí**: Khi các AI coding agent (như Claude Code, Cursor, Cline) thực thi các lệnh terminal hoặc đọc file, lượng dữ liệu thô khổng lồ (như snapshot Playwright, log truy cập, git diff) nhanh chóng làm đầy context window và tiêu tốn lượng lớn token.
- **Giải pháp nén dữ liệu**:
    - **Context Mode**: Sử dụng SQLite và FTS5 để theo dõi lịch sử chỉnh sửa file, thao tác git và lỗi. Khi hội thoại bị nén, nó truy xuất thông tin liên quan qua tìm kiếm BM25 thay vì nạp lại toàn bộ dữ liệu thô, giúp giảm dung lượng từ 315 KB xuống 5.4 KB (giảm 98%).
    - **RTK (Rust CLI proxy)**: Đánh chặn các lệnh shell thông dụng (ls, cat, git, cargo test, pytest) và nén kết quả trước khi đưa vào LLM. Ví dụ: chỉ hiển thị các test bị lỗi, rút gọn git diff, hiển thị cấu trúc cây thay vì danh sách file chi tiết.
    - **Caveman**: Một kỹ năng/proxy cho Claude Code giúp cắt giảm 65% token bằng cách huấn luyện agent nói và đọc ngắn gọn, loại bỏ các từ thừa thãi (kiểu nói của người tối cổ) mà vẫn giữ nguyên logic xử lý.
- **Giải pháp tối ưu hóa chi phí token**:
    - **OmniRoute**: Cổng kết nối AI miễn phí (giấy phép MIT) tổng hợp các gói miễn phí của 42 nhà cung cấp (340 provider, 1200+ model như Kimi, Claude, GPT, Gemini, DeepSeek) để cung cấp khoảng 1.51 tỷ token miễn phí mỗi tháng. Hỗ trợ nén RTK+Caveman giúp tiết kiệm 15-95% token.
    - **FreeLLMAPI**: Proxy tương thích OpenAI gom gói miễn phí của 28 nhà cung cấp LLM (~4 tỷ token/tháng) với cơ chế tự động chuyển đổi (failover) khi bị giới hạn băng thông (rate limit).

## Nguồn (6)
- [[2026-08-22_radar_mksglucontext-mode|mksglu/context-mode]] · [link](https://github.com/mksglu/context-mode)
- [[2026-08-22_radar_diegosouzapwOmniRoute|diegosouzapw/OmniRoute]] · [link](https://github.com/diegosouzapw/OmniRoute)
- [[2026-08-22_radar_Alishahryar1free-claude-code|Alishahryar1/free-claude-code]] · [link](https://github.com/Alishahryar1/free-claude-code)
- [[2026-08-21_radar_rtk-airtk|rtk-ai/rtk]] · [link](https://github.com/rtk-ai/rtk)
- [[2026-08-21_radar_tashfeenahmedfreellmapi|tashfeenahmed/freellmapi]] · [link](https://github.com/tashfeenahmed/freellmapi)
- [[2026-08-21_radar_JuliusBrusseecaveman|JuliusBrussee/caveman]] · [link](https://github.com/JuliusBrussee/caveman)