---
aliases:
- LLM Training Pipeline
- Direction-Stratified Distillation
- Weight-Space Programming
- PDDL Planning
- Post-Training
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: '2026-12-21'
---

# Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Quy trình huấn luyện LLM hiện đại phân tách rõ 7 giai đoạn, ưu tiên chất lượng dữ liệu (như FineWeb 15T tokens) hơn số lượng thô.
- Phương pháp Direction-Stratified Distillation (DSD) giữ tỷ lệ 40% token cải thiện nhiễu tín hiệu tốt nhất, giải quyết sự mất cân bằng hướng trong chưng cất trực tuyến (on-policy distillation).
- Weight-Space Programming ([[Radar — Chỉnh sửa trọng số trực tiếp (WSP) bằng AI Agent để khắc phục lỗi biểu diễn|WSP]]) đóng vai trò sửa lỗi định dạng và điểm dừng câu phản hồi chứ không thể thay thế thuật toán học tăng cường GRPO.
- Mô hình suy luận 7B đạt tỷ lệ giải toán lập kế hoạch PDDL 21.9% sau hậu huấn luyện chung (CoT/RL) mà không cần tiếp xúc với dữ liệu PDDL chuyên biệt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM (chi tiết)|Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM — chi tiết]]

## Nguồn (4)
- [[2026-12-18_radar_Direction-Stratified_Distillat|Direction-Stratified Distillation: Directional Supervision and Gradient Concentration in On-Policy Distillation]] · [link](https://arxiv.org/abs/2612.26111) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_MarkTechPost_outlines_LLM_trai|MarkTechPost outlines LLM training pipeline from data to reasoning models]] · [link](https://digestai.news/story/marktechpost-outlines-llm-training-pipeline-from-data-to-reasoning-mod?utm_source=rss) · 📅 Sun, 13 Dec 2026 11:27:32 GMT
- [[2026-12-18_radar_Can_Weight-Space_Programming_R|Can Weight-Space Programming Replace GRPO for LLM Post-Training?]] · [link](https://arxiv.org/abs/2612.25872) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Can_LLMs_Plan_Without_PDDL_Pos|Can LLMs Plan Without PDDL Post-Training?]] · [link](https://arxiv.org/abs/2612.25471) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học Liên tục, Tinh chỉnh và Alignment cho LLM]]
- [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM]]
- [[Radar — Tinh chỉnh LLM quy mô lớn bằng Chiến lược Tiến hóa (ES)]]
- [[Radar — Đại số Post-Training- Trộn mô hình và chắt lọc kiến thức trên LLM]]