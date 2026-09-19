---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_affaan-mECC_The_agent_harness_p|2026-06-20 GitHub - affaan-mECC
  The agent harness p]]'
status: draft
summary: Công cụ bảo mật và quét cấu hình cho Claude Code, cung cấp 1,282 bài kiểm
  thử và các quy tắc phân tích tĩnh để ngăn chặn việc triển khai mã không an toàn.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: []
---

# AgentShield

Công cụ bảo mật và quét cấu hình [[Claude Code]], được xây dựng tại [[Claude Code]] Hackathon tháng 2/2026, cung cấp 1,282 test, độ bao phủ mã nguồn 98% và 102 quy tắc phân tích tĩnh.

## Tổng quan và Khả năng Kỹ thuật
AgentShield là giải pháp bảo mật phân phối qua gói npm `ecc-agentshield` (tích hợp vào ECC từ phiên bản 1.6.0). Hệ thống bao gồm 1,282 bài kiểm thử, đạt độ bao phủ mã nguồn 98% và tích hợp 102 quy tắc phân tích tĩnh. Chức năng cốt lõi của AgentShield là quét các cấu hình [[Claude Code]] trên 5 danh mục khác nhau, nổi bật với hệ thống phát hiện thông tin mật (secrets detection) chứa 14 mẫu nhận diện. 

Khi phát hiện các vấn đề nghiêm trọng, công cụ sẽ trả về mã thoát (exit code) bằng 2 nhằm đóng vai trò làm build gate ngăn chặn việc triển khai mã không an toàn. Đặc biệt, khi sử dụng cờ `--opus`, AgentShield sẽ khởi chạy đường ống (pipeline) gồm ba tác nhân Claude Opus 4.6 hoạt động theo mô hình đội đỏ / đội xanh / kiểm toán viên (`red-team/blue-team/auditor`) để kiểm tra an ninh toàn diện.

## Liên quan
- [[AutoGPT Platform]]
- [[Claude Code]]