---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Mô hình hội thoại song công tiếng Nga OMNIVIA — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình hội thoại song công tiếng Nga OMNIVIA]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

OMNIVIA là hệ thống AI thoại toàn song công mã nguồn mở đầu tiên được tối ưu riêng cho tiếng Nga. Kiến trúc của OMNIVIA chia làm hai phần tách biệt: Thinker (mô hình ngôn ngữ đảm nhận suy luận sâu, phân tích video hoặc gọi công cụ) và Talker (mô hình giọng nói 3B tham số duy trì giao tiếp). Trong lúc Thinker xử lý tác vụ phức tạp, Talker vẫn tiếp tục trò chuyện với người dùng, tạo các tiếng đệm tự nhiên và phản hồi lại khi bị người dùng ngắt lời với thời gian trễ chỉ 80 ms.

Nhóm phát triển đã áp dụng phương pháp học tăng cường GRPO phân bổ phần thưởng theo từng khung hình (frame-level reward) giúp nâng cao kỹ năng lắng nghe chủ động. Nhờ kỹ thuật tối ưu dòng dữ liệu và lượng hóa INT8, OMNIVIA có thể vận hành mượt mà theo thời gian thực trên các dòng card đồ họa phổ thông như RTX 3080 10GB. Mô hình đạt điểm trung bình 4,48/5 trên bảng đánh giá Full-Duplex-Bench-v2 bản tiếng Nga.

---

## Nguồn (1)
- [[2026-12-30_radar_OMNIVIA_Technical_Report|OMNIVIA Technical Report]] · [link](https://arxiv.org/abs/2612.45296) · 📅 2026-12-29T00:00:00.000Z
