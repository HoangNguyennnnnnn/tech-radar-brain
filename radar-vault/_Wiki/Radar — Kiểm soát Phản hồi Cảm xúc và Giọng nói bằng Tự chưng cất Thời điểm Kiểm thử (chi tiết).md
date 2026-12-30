---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-30'
---

# Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Trong các cuộc trò chuyện bằng giọng nói kéo dài, trạng thái cảm xúc hay ngữ điệu của người dùng thường thay đổi hoặc bộc lộ ngầm mà không được nhắc lại bằng lời. Các mô hình ngôn ngữ thoại (Speech LLM) truyền thống phải đọc lại toàn bộ lịch sử hội thoại ở mỗi lượt, làm suy giảm các tín hiệu giọng nói mỏng manh khi đoạn hội thoại dài ra. 
Nghiên cứu đề xuất phương pháp **SOFT (Self-distillation Of [[Radar — Kiểm soát Phản hồi Cảm xúc và Giọng nói bằng Tự chưng cất Thời điểm Kiểm thử|Fast-weights]] at [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|Test-time]])**. Ở mỗi lượt tương tác, mô hình gốc (teacher) đọc toàn bộ lịch sử và huấn luyện một mô hình student cực nhẹ (chỉ 0.08M–0.13M trọng số) trong một cửa sổ ngắn. Student sẽ cập nhật các phản hồi tốt hơn vào lịch sử cho các lượt tiếp theo. Đánh giá từ cả con người và LLM Judge trên hai mô hình nền tảng chứng minh SOFT duy trì sự nhất quán về cảm xúc và phong cách giao tiếp tốt hơn hẳn so với việc đọc lại toàn bộ lịch sử thô.

---

## Nguồn (1)
- [[2026-12-18_radar_Internalizing_the_Unspoken_Tes|Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models]] · [link](https://arxiv.org/abs/2612.25816) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tương tác giọng nói và Đa phương thức (Voice & Multimodal)]]