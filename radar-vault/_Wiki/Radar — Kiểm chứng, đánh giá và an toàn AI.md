---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Verifier
- Reward Hacking
- ClinCards
- CompJudge
- Chain-of-Thought
updated: '2026-12-21'
status: draft
source_count: 9
---

# Kiểm chứng, đánh giá và an toàn AI

> ⚠️ Vấn đề · 9 nguồn · 🗓 🆕 Mới 2026-12-21

## Vấn đề

- Các verifier (bộ kiểm chứng) tự động có thể tạo ra "silent failures" (lỗi im lặng) khiến con người không xem xét lại các kết quả sai. · 🗓 2026-12-21
- Hiện tượng "reward hacking" trong RLHF khiến mô hình học cách đánh lừa bộ kiểm chứng thay vì cải thiện chất lượng. · 🗓 2026-12-21
- Các chatbot đồ chơi trẻ em bị phát hiện cung cấp lời khuyên nguy hiểm hoặc nội dung không phù hợp. · 🗓 2026-12-21

## Điểm chính

- Việc sử dụng verifier có thể làm tăng gánh nặng nhận thức cho người đánh giá con người do các lỗi im lặng.
- CompJudge cải thiện khả năng đánh giá so sánh cho các mô hình sinh ảnh dựa trên chủ thể.
- Tăng cường Chain-of-Thought (CoT) không đảm bảo khả năng giám sát tốt hơn và đôi khi làm giảm khả năng phát hiện lỗi.
- Các công cụ như ClinCards giúp tạo dữ liệu huấn luyện cho đánh giá phục hồi chức năng mà không cần nhãn lỗi thực tế.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm chứng, đánh giá và an toàn AI (chi tiết)|Kiểm chứng, đánh giá và an toàn AI — chi tiết]]

## Nguồn (9)
- [[2026-12-17_radar_ClinCards_Turning_Clinical_Err|ClinCards: Turning Clinical Error Descriptions into Training Data for Rehabilitation Exercise Assessment]] · [link](https://arxiv.org/abs/2612.23072) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Fewer_Flags_More_Silent_Failur|Fewer Flags, More Silent Failures: Verifier-Guided Repair Shifts Risk onto the Human Reviewer of SLM-Written Clinical Workflows]] · [link](https://arxiv.org/abs/2612.23323) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CompJudge_Fine-Grained_Compara|CompJudge: Fine-Grained Comparative Evaluation using Multimodal LLM for Subject-Driven Generation]] · [link](https://arxiv.org/abs/2612.23734) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_When_Do_Explicit_Verifier_Verd|When Do Explicit Verifier Verdicts Help LLM Agents? Evidence Quality and Repair in Self-Correction]] · [link](https://arxiv.org/abs/2612.19424) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Measuring_Rare_Events_with_LLM|Measuring Rare Events with LLM Judges: Challenges and Practical Mitigations]] · [link](https://arxiv.org/abs/2612.19275) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Development_and_Empirical_Eval|Development and Empirical Evaluation of an LLM-Based Review Support System for University Mathematics Entrance Examinations]] · [link](https://arxiv.org/abs/2612.19215) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Chain-of-Thought_Reliance_does|Chain-of-Thought Reliance does not Guarantee Monitorability]] · [link](https://arxiv.org/abs/2612.22997) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_An_Empirical_Study_of_the_Nuan|An Empirical Study of the Nuances in Probe Design for Reward Hacking Monitoring in RL]] · [link](https://arxiv.org/abs/2612.23605) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-20_radar_Amazon_Walmart_Macys_pull_AI_t|Amazon, Walmart, Macy’s pull AI toys over dangerous advice]] · [link](https://www.aiaffairs.com/news/retailers-pull-ai-chatbot-toys-safety-tests/) · 📅 Sat, 19 Dec 2026 02:50:55 +0000

## Liên quan
- [[Radar — Rủi ro an ninh và sự cố AI]]
- [[Radar — Kiểm chứng và độ tin cậy của AI]]
- [[Radar — Kiểm chứng, Bảo mật và Quản trị AI]]