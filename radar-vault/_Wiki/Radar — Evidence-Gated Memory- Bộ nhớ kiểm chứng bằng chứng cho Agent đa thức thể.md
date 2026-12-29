---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Evidence-Gated Memory
- EGM
- Multimodal Agents
- Self-Improving Agents
- ADAS-MM
updated: '2026-12-29'
status: draft
source_count: 1
---

# Evidence-Gated Memory: Bộ nhớ kiểm chứng bằng chứng cho Agent đa thức thể

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Chỉ ra tính thiếu ổn định trong học tập của Agent: Độ chính xác của 1 ReAct agent có thể biến động 7.7 điểm phần trăm giữa 3 lần chạy trên cùng 100 câu hỏi, khiến việc đánh giá cải tiến bị nhiễu.
- Đề xuất Evidence-Gated Memory (EGM): Sử dụng vết thực thi có nhãn để chẩn đoán lỗi và đánh giá lặp lại các thay đổi trước khi lưu vào bộ nhớ.
- Đạt mức cải thiện độ chính xác từ 4.8 đến 10.0 điểm phần trăm so với ReAct agent ban đầu trên 2 benchmark công cụ đa thức thể.
- Vượt trội hơn phương pháp meta-agent ADAS-MM từ 5.7 đến 9.4 điểm.
- Chỉ ra rằng việc chỉ đánh giá cải tiến 1 lần sẽ làm giảm độ chính xác trên tập test tới 4.2 điểm do chọn nhầm các "vòng may mắn" (lucky runs).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Evidence-Gated Memory- Bộ nhớ kiểm chứng bằng chứng cho Agent đa thức thể (chi tiết)|Evidence-Gated Memory: Bộ nhớ kiểm chứng bằng chứng cho Agent đa thức thể — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Lucky_Runs_or_Real_Lessons_Evi|Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents]] · [link](https://arxiv.org/abs/2612.32088) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cơ chế kiểm soát bộ nhớ ADMIT cho AI Agent hỏi đáp tài liệu]]
- [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent]]