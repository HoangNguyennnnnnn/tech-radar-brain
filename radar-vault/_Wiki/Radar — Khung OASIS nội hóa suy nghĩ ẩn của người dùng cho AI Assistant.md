---
aliases:
- OASIS
- Latent Thoughts
- Asymmetric Self-Distillation
- User Simulator
- AI Assistant
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-22
---

# Khung OASIS nội hóa suy nghĩ ẩn của người dùng cho AI Assistant

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- OASIS là khung huấn luyện 3 giai đoạn giúp AI Assistant tự tiến hóa bằng cách thấu hiểu suy nghĩ ẩn (latent thoughts) của người dùng mà không cần mô hình thầy mạnh hơn.
- Giả định rằng lời nói của người dùng chỉ phản ánh một phần ý định, ưu tiên và mối lo ngại thực sự.
- Sử dụng bộ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|mô phỏng người dùng]] (user simulator) để bộc lộ các trạng thái ẩn phục vụ huấn luyện khởi động lạnh (supervised cold-start).
- Áp dụng kỹ thuật tự chưng cất bất đối xứng (asymmetric self-distillation) để thu hẹp khoảng cách giữa góc nhìn đặc quyền (chứa suy nghĩ ẩn) và góc nhìn quan sát (chỉ có hội thoại).
- Cải thiện hiệu suất trợ lý lên tới 52.4% trên WildBench và 22% trên DianJin-CSC so với tinh chỉnh SFT ban đầu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung OASIS nội hóa suy nghĩ ẩn của người dùng cho AI Assistant (chi tiết)|Khung OASIS nội hóa suy nghĩ ẩn của người dùng cho AI Assistant — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Learning_from_What_Users_Do_No|Learning from What Users Do Not Say: Self-Evolving Assistants by Internalizing Latent Thoughts]] · [link](https://arxiv.org/abs/2612.30186) · 📅 Mon, 21 Dec 2026 00:00:00 -0500