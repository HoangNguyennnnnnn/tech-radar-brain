---
type: note
aliases:
- Conversational Memory
- Reranker
- Temporal Conflict
- MemReranker-4B
- LongMemEval-S
- MemConflict
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-29'
---

# Hạn chế của mô hình Reranker trong giải quyết xung đột bộ nhớ hội thoại

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Vấn đề

- Các mô hình xếp hạng lại ([[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|reranker]]) gặp thất bại nghiêm trọng khi xử lý các thông tin xung đột theo thời gian trong bộ nhớ hội thoại (ví dụ: người dùng đổi ý hoặc cập nhật thông tin mới). · 🗓 2026-12-22
- Tất cả 9 mô hình chấm điểm trang thử nghiệm đều thất bại 100% trong bài kiểm tra tráo đổi ngày tháng 4 chiều (four-way date-swap tests). · 🗓 2026-12-22
- Các mô hình như MemReranker-4B và BGE-Reranker-v2-M3 có xu hướng thiên lệch vô điều kiện nghiêng về thông tin xuất hiện sau (favoring later report) mà không thực sự hiểu câu hỏi đang hỏi về mốc thời gian quá khứ hay hiện tại. · 🗓 2026-12-22

## Điểm chính

- Xây dựng bài kiểm tra tráo đổi ngày tháng 4 chiều để cô lập khả năng chọn lọc thông tin nhạy cảm với hướng thời gian.
- Trên LongMemEval-S (470 câu hỏi), MemReranker-4B cải thiện số câu trả lời được chấp nhận từ 287 lên 323 so với hợp nhất lai (hybrid fusion).
- Tuy nhiên, khi đảo ngược mốc thời gian truy vấn, mô hình mất hoàn toàn khả năng phân biệt, tỷ lệ vượt qua bài kiểm tra thời gian rơi về 0/100.
- Việc cung cấp trực tiếp nhãn thời gian chuẩn giúp [[Radar — Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces)|Gemma]] 3 12B tăng tỷ lệ gọi tên đúng từ 43/100 lên 99/100.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế của mô hình Reranker trong giải quyết xung đột bộ nhớ hội thoại (chi tiết)|Hạn chế của mô hình Reranker trong giải quyết xung đột bộ nhớ hội thoại — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_When_Does_Reranking_Resolve_Co|When Does Reranking Resolve Conflicts in Conversational Memory?]] · [link](https://arxiv.org/abs/2612.30091) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Ảnh hưởng của thay đổi ngữ cảnh huấn luyện đến khả năng ghi nhớ sự kiện cá nhân]]