---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Reasoning LLMs
- Inference Cost
- Chain-of-Thought
- GSM8K-Quiz
- Token Efficiency
- PPO
updated: '2026-12-22'
status: draft
source_count: 1
---

# Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Đặt nhiều câu hỏi vào cùng một prompt dưới một ngân sách token phản hồi chung giúp LLM tự ngầm rút ngắn chuỗi suy luận (CoT) mà không cần hàm phạt độ dài thủ công.
- Huấn luyện Qwen2.5-Math-1.5B-Instruct bằng học tăng cường PPO trên các bộ bài thi nhóm GSM8K-Quiz và Math-Quiz (5 câu/prompt).
- Mô hình tự phân bổ ngân sách tính toán: dành nhiều token suy luận cho câu khó và ít token hơn cho câu dễ.
- Tiết kiệm 50% số lượng token suy luận trên GSM8K-Quiz và 35% trên Math-Quiz so với mô hình gốc nhưng duy trì độ chính xác tương đương.
- Khả năng suy luận ngắn gọn, hiệu quả vẫn được duy trì khi quay lại giải các câu hỏi đơn lẻ truyền thống.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question (chi tiết)|Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Thinking_Fast_When_You_Have_No|Thinking Fast When You Have No Time: Training Reasoning LLMs Under Time Constraints]] · [link](https://arxiv.org/abs/2612.29871) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái]]
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]
- [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]]