---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Frozen LLM Agents
- Black-box Optimization
- Tool Call Prediction
- Residual Stream
- Hidden States
updated: '2026-12-23'
status: draft
source_count: 2
---

# Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Các lệnh gọi công cụ (tool call) trong tương lai của LLM Agent có thể giải mã tuyến tính trực tiếp từ trạng thái ẩn residual-stream đóng băng ở độ sâu khoảng 3/4 mô hình.
- Mạng MLP 1,01 triệu tham số đọc trạng thái ẩn này có thể dự đoán bước gọi công cụ trước 0,09 ms mà không cần tinh chỉnh LLM hay tốn chi phí chạy mô hình phụ.
- Tối ưu hóa agent có LLM đóng băng (Frozen LLMs) thông qua điều chỉnh prompt, bộ nhớ RAG, routing và bộ điều phối giúp nâng hiệu năng mà không tốn chi phí huấn luyện lại trọng số.
- Độ chính xác dự đoán công cụ $k=1$ bước tới biến thiên dưới 2 điểm phần trăm trên 3 kiến trúc mô hình khác nhau, chứng minh thông tin kế hoạch hành vi được mã hóa sẵn trong kích hoạt nội tại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng (chi tiết)|Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng — chi tiết]]

## Nguồn (2)
- [[2026-12-23_radar_Reinforcement_Learning_for_AI_|Reinforcement Learning for AI Agents with Frozen LLMs]] · [link](https://arxiv.org/abs/2612.31743) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Reading_the_Plan_Multi-Horizon|Reading the Plan: Multi-Horizon Future-Action Prediction from Frozen Hidden States in LLM Agents]] · [link](https://arxiv.org/abs/2612.31866) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tìm kiếm Tín hiệu Đầu tư Alpha Bằng Agent Kết hợp Tri thức Y văn]]
- [[Radar — Nghiên cứu loại bỏ hành vi từ chối của mô hình ngôn ngữ lớn]]
- [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ]]