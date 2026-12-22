---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Fault Attribution
- Agent Traces
- Who&When Pro
- Magentic-One
- Gemma
- DeepSeek
updated: '2026-12-22'
status: draft
source_count: 1
---

# Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Đánh giá khả năng tìm vị trí lỗi bị cài cắm (injected fault) của LLM khi vị trí lỗi thay đổi qua các lần thực hiện cùng một tác vụ (339 cặp vết hoạt động).
- Với câu trả lời trực tiếp, Gemma, DeepSeek và GLM lần lượt xác định đúng 73.8%, 70.4% và 54.8% các lỗi đơn lẻ.
- Tỷ lệ xác định đúng lỗi ở cả hai lượt trong cặp vết hoạt động giảm xuống còn 56.6% (Gemma), 49.3% (DeepSeek) và 29.8% (GLM).
- Bật chế độ suy nghĩ (thinking) và tăng giới hạn đầu ra giúp Gemma giải quyết được 66.1% số cặp.
- Phân tích chỉ ra rằng việc thành công ở từng cặp vết hoạt động chưa đủ để kết luận LLM thực sự có khả năng suy luận xuyên suốt toàn bộ cuộc hội thoại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces) (chi tiết)|Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Same_Question_Different_Fault_|Same Question, Different Fault: Testing Agent Failure Attribution on Matched Traces]] · [link](https://arxiv.org/abs/2612.30344) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn]]