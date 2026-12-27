---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Financial AI Agent
- Portfolio Advice
- Benchmark Sensitivity
- Tool Deference
- Asset Allocation
- GPT-5.6-Luna
- Claude-Sonnet-5.5
updated: '2026-12-27'
status: draft
source_count: 1
---

# Rủi ro an toàn và độ nhạy của AI Agent trong tư vấn đầu tư tài chính

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- Các AI Agent tài chính có hiện tượng nhạy cảm cao với điểm chuẩn (benchmark sensitivity): thay đổi lưới tham số khiến mức chênh lệch tài sản dự báo của gpt-5.6-luna tăng vọt từ $917 lên $1,872. · 🗓 2026-12-22
- Sự tuân thủ mù quáng với đầu ra công cụ (tool-output deference): gpt-5.6-luna sao chép 14/16 danh mục đầu tư giả lập vi phạm nghiêm trọng hạn mức tiền mặt tối thiểu được in sẵn; claude-sonnet-5.5 sao chép 9/16 danh mục. · 🗓 2026-12-22
- Nguy cơ phê duyệt các danh mục đầu tư không an toàn do Agent không tự kiểm tra các ràng buộc tài chính cứng. · 🗓 2026-12-22

## Điểm chính

- Đánh giá an toàn trên 16 tác vụ phân bổ tài sản gia đình giả lập đối với hai mô hình gpt-5.6-luna và claude-sonnet-5.5.
- Xác định hai lỗi cốt lõi: biến động khuyến nghị theo benchmark chuẩn và chấp nhận vô điều kiện các dữ liệu đầu vào từ công cụ phụ trợ dù vi phạm quy tắc an toàn.
- Đề xuất quy tắc phê duyệt bắt buộc: phải kiểm tra các ràng buộc tài chính cứng (như trần tiền mặt) bằng mã nguồn ngoài LLM trước khi phê duyệt bất kỳ danh mục đầu tư nào.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro an toàn và độ nhạy của AI Agent trong tư vấn đầu tư tài chính (chi tiết)|Rủi ro an toàn và độ nhạy của AI Agent trong tư vấn đầu tư tài chính — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Verify_Before_You_Sign_Benchma|Verify Before You Sign: Benchmark Sensitivity and Tool-Output Deference in LLM Portfolio Advice]] · [link](https://arxiv.org/abs/2612.29821) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tính thiếu ổn định trong tư vấn tài chính cá nhân của LLM]]
- [[Radar — Đánh giá tác động thao túng của mô hình AI theo tiêu chuẩn Ủy ban Châu Âu]]
- [[Radar — Rủi ro từ giải thích của AI Agent đối với cổng kiểm duyệt (Action Gate)]]