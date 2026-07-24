---
source_count: 1
sources:
- '[[2026-06-22_radar_Codex_logging_bug_may_write_TB|2026-06-22 radar Codex logging
  bug may write TB]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Codex Logging Bug (GitHub Issue 28224)

Một sự cố quan trọng liên quan đến công cụ Codex của OpenAI đã được ghi nhận trên GitHub (Issue #28224) và thu hút thảo luận sôi nổi trên Hacker News (id: 48626930 với 114 điểm và 68 bình luận).

## Mô tả sự cố
Lỗi phát sinh từ cơ chế ghi nhật ký (Logging) của Codex, trong đó hệ thống vô tình ghi lượng dữ liệu khổng lồ lên tới hàng Terabyte (TBs) vào ổ đĩa cục bộ (local SSDs). Vấn đề này gây nguy cơ làm cạn kiệt dung lượng lưu trữ, làm suy giảm tuổi thọ phần cứng của ổ SSD do ghi quá nhiều (excessive write endurance wear) và ảnh hưởng đến hiệu năng hệ thống của người dùng.

## Liên kết liên quan
- Công nghệ liên quan: Codex, [[Large Language Model]]
- Vấn đề hệ thống: [[Tham chiếu — Guardrails & Edge cases]], [[Tool — Error Book (tự sửa lỗi)]]