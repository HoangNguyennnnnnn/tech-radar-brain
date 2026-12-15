---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- BluePen
- Multi-Turn Interactions
- User Information Gap
- Self-Distillation
- Adaptive Questioning
updated: '2026-12-15'
status: draft
source_count: 1
---

# Khung tương tác đa lượt BluePen thu thập thông tin người dùng hiệu quả

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- BluePen là khung giúp LLM học cách đặt câu hỏi thông minh để khai thác thông tin từ người dùng mới và biết dừng lại đúng lúc khi câu hỏi thêm không mang lại giá trị.
- Giải quyết hạn chế của việc chỉ đánh giá tương tác qua kết quả cuối cùng (vốn không cho biết câu hỏi nào có ích hoặc có nên hỏi tiếp không).
- Huấn luyện sử dụng thông tin người dùng đặc quyền (privileged info) để tự phê bình câu hỏi lặp/thiếu, sau đó truyền đạt tri thức qua tự chắt lọc (self-distillation).
- Khi triển khai thực tế (không có thông tin đặc quyền), BluePen giúp tăng tỷ lệ dự đoán đúng chiến lược tập luyện từ 70.45% lên 74.66% và đáp án y tế từ 51.93% lên 59%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung tương tác đa lượt BluePen thu thập thông tin người dùng hiệu quả (chi tiết)|Khung tương tác đa lượt BluePen thu thập thông tin người dùng hiệu quả — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Learning_How_to_Ask_Closing_th|Learning How to Ask: Closing the User Information Gap through Multi-Turn Interactions]] · [link](https://arxiv.org/abs/2612.17625) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chỉ số Tự nhận thức (Self-Awareness Index) ở các LLM hàng đầu]]