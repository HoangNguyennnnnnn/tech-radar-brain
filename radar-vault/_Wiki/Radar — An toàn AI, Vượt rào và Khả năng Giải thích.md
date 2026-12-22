---
aliases:
- Prefill Jailbreak
- PRISM
- MedFailBench
- Transcoders
- T5-CSBoost
- Falsifiable Release Gates
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-09'
---

# An toàn AI, Vượt rào và Khả năng Giải thích

> ⚠️ Vấn đề · 7 nguồn · 🗓 🆕 Mới 2026-07-19

## Điểm chính

- Nghiên cứu cơ chế "Prefill Jailbreak" chỉ ra hành vi từ chối (refusal) của LLM là một tính toán nông ở giai đoạn phản hồi sớm và dễ bị vô hiệu hóa bởi cơ chế [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI|autoregressive]] thông thường.
- Bộ dò [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)|PRISM]] giúp phát hiện nguy hiểm vật lý (physical danger) từ trạng thái ẩn của LLM với độ chính xác cao, vượt qua các bộ lọc văn bản thông thường.
- MedFailBench cung cấp một benchmark do bác sĩ xây dựng để kiểm tra ranh giới an toàn của AI y tế thông qua phân loại lỗi và mức độ nghiêm trọng.
- Phương pháp [[Radar — Phát triển Phần mềm, Toán học và Công nghệ Truyền thống|Random Logit Scaling]] ([[Radar — Phát triển Phần mềm, Phần cứng truyền thống và An ninh mạng|RLS]]) giúp bảo vệ mạng thần kinh sâu trước các cuộc tấn công mẫu đối nghịch hộp đen bằng cách làm giả điểm số đầu ra.
- Sử dụng Transcoders (PLTs) giúp xây dựng đồ thị quy gán để phát hiện và phân tích mạch hành vi lừa dối (deception) trong LLM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích (chi tiết)|An toàn AI, Vượt rào và Khả năng Giải thích — chi tiết]]

## Nguồn (7)
- [[2026-07-18_radar_Falsifiable_Release_Gates_for_|Falsifiable Release Gates for Self-Improving Systems]] · [link](https://arxiv.org/abs/2607.13070) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_When_Words_Are_Safe_But_Action|When Words Are Safe But Actions Kill: Probing Physical Danger Beyond Text Safety in Hidden-State Risk Space]] · [link](https://arxiv.org/abs/2607.15218) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_T5-CSBoost_Adversarial_Perturb|T5-CSBoost: Adversarial Perturbation Resistant LLM Fingerprinting]] · [link](https://arxiv.org/abs/2607.14113) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_MedFailBench_A_Clinician-Built|MedFailBench: A Clinician-Built Open-Source Benchmark for Medical AI Safety Boundary Inspection]] · [link](https://arxiv.org/abs/2607.15166) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Random_Logit_Scaling_Defending|Random Logit Scaling: Defending Deep Neural Networks Against Black-Box Score-Based Adversarial Example Attacks]] · [link](https://arxiv.org/abs/2607.14921) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Breaking_Refusal_in_the_First_|Breaking Refusal in the First Half: A Mechanistic Study of the Prefill Jailbreak]] · [link](https://arxiv.org/abs/2607.14147) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Transcoders_for_Investigating_|Transcoders for Investigating Deception in Language Models]] · [link](https://arxiv.org/abs/2607.14791) · 📅 Sat, 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]]
- [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak]]
- [[Radar — Suy luận LLM Local và Xử lý Dữ liệu Bảo mật]]
- [[Radar — Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM-Agent]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]]
- [[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery (chi tiết)]]