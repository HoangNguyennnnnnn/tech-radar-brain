---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- MOPD-Bench
- UniCal
- Shared Judge Divergence
- AlienLab
- LiveGeneBench
- Trait-space Monitoring
updated: '2026-12-30'
status: draft
source_count: 7
---

# Đánh giá, An toàn và Kiểm soát mô hình

> ⚠️ Vấn đề · 7 nguồn · 🗓 🆕 Mới 2026-12-25

## Vấn đề

- Các mô hình "giám khảo" (LLM judges) thường có thiên kiến chung, không phản ánh đúng đánh giá của con người. · 🗓 2026-12-25
- Jailbreak (vượt rào bảo mật) có thể chuyển giao giữa các kiến trúc mô hình khác nhau, gây rủi ro bảo mật hệ thống. · 🗓 2026-12-25
- Sự khác biệt về ngữ cảnh tình huống ảnh hưởng đến quyết định của LLM nhiều hơn cả kỹ thuật prompting. · 🗓 2026-12-25
- Hiện tượng "Emergent Misalignment" (lệch chuẩn đột ngột) khi tinh chỉnh mô hình hẹp vẫn khó phát hiện sớm. · 🗓 2026-12-25

## Điểm chính

- MOPD-Bench chỉ ra rằng các mô hình chuyên gia khi kết hợp vẫn gặp khó khăn trong các nhiệm vụ đa vòng (multi-turn).
- UniCal chứng minh jailbreak có thể được thực hiện qua các interface low-dimensional dùng chung.
- AlienLab cho thấy khoảng cách lớn giữa mô hình đóng và mở trong việc khám phá khoa học.
- Trait-space Monitoring cung cấp phương pháp giám sát drift (lệch) trong quá trình tinh chỉnh để ngăn chặn hành vi nguy hiểm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá, An toàn và Kiểm soát mô hình (chi tiết)|Đánh giá, An toàn và Kiểm soát mô hình — chi tiết]]

## Nguồn (7)
- [[2026-12-25_radar_Benchmarking_Multi-Teacher_On-|Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation]] · [link](https://arxiv.org/abs/2612.36522) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_Context_Not_Craft_Situational_|Context, Not Craft: Situational Context Outweighs Prompting Techniques in LLM Decision Support]] · [link](https://arxiv.org/abs/2612.36623) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_One_Calibration_Many_Requests_|One Calibration, Many Requests: Amortized Black-Box Multimodal Jailbreaking via Cross-Model Refusal Coordinates]] · [link](https://arxiv.org/abs/2612.30987) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_Agreement_Is_Not_Alignment_Mea|Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels]] · [link](https://arxiv.org/abs/2612.36354) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_AlienLab_Discovering_Counterfa|AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation]] · [link](https://arxiv.org/abs/2612.37602) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_LiveGeneBench_Evaluating_Auton|LiveGeneBench: Evaluating Autonomous AI Agents on Prospective Human Genetic Discovery and Mechanistic Translation]] · [link](https://arxiv.org/abs/2612.34691) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Trait-space_Monitoring_for_Eme|Trait-space Monitoring for Emergent Misalignment During Supervised Finetuning]] · [link](https://arxiv.org/abs/2606.07631) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn, Bảo mật và Đánh giá AI]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]
- [[Radar — Kiểm chứng và độ tin cậy của AI]]
- [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI]]