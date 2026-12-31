---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- MemRetain
- Silent Forgetting
- Longitudinal Protocol
- Variance-Prioritized Replay
- Memory Builder
- GRPO
updated: '2026-12-31'
status: draft
source_count: 1
---

# Khung MemRetain chống quên thầm lặng trong bộ nhớ dài hạn của LLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Định nghĩa và đo lường sự cố "Quên thầm lặng" (Silent Forgetting): quá trình duy trì bộ nhớ mới làm hỏng các tri thức cũ đã lưu trước đó mà các hàm thưởng chuẩn không phát hiện ra.
- MemRetain áp dụng kỹ thuật phát lại câu hỏi lịch sử (retention replay) làm phần thưởng duy trì bộ nhớ trong quá trình huấn luyện bằng Học tăng cường (RL).
- Phát hiện ~75% các nhóm phát lại thông thường không tạo ra tín hiệu học tập (do điểm số giống hệt nhau qua các lần chạy).
- Đưa ra cơ chế VPR (Variance-Prioritized Replay) ưu tiên ngân sách phát lại cho các câu hỏi có độ biến thiên câu trả lời cao giữa các đợt phát hành để tạo độ dốc GRPO hiệu quả.
- Giảm tỷ lệ quên thầm lặng (SilF) trên 3 bộ dữ liệu LoCoMo, LongMemEval và PerLTQA, đồng thời nâng cao độ chính xác tổng thể ở cuối cuộc hội thoại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung MemRetain chống quên thầm lặng trong bộ nhớ dài hạn của LLM (chi tiết)|Khung MemRetain chống quên thầm lặng trong bộ nhớ dài hạn của LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_MemRetain_Combating_Silent_For|MemRetain: Combating Silent Forgetting in Long-Term Memory Construction via Variance-Prioritized Retention Replay]] · [link](https://arxiv.org/abs/2612.30181) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiến trúc bộ nhớ lai tự chủ MemGist cho LLM]]