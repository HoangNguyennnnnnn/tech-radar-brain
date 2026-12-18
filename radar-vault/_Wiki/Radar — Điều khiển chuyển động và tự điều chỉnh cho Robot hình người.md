---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Humanoid Robot
- EDIT
- SoLO
- Central Pattern Generators
- Skateboard Humanoid
- Weight-Space Editing
updated: '2026-12-18'
status: draft
source_count: 5
---

# Điều khiển chuyển động và tự điều chỉnh cho Robot hình người

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- EDIT cho phép LLM chỉnh sửa trực tiếp trọng số mạng thần kinh của chính sách điều khiển robot hình người ở thời điểm inference mà không cần lan truyền ngược (backpropagation).
- EDIT khôi phục thành công khả năng di chuyển trong 30/32 trường hợp hỏng cảm biến hoặc bộ truyền động với thời gian xử lý trung bình 36 giây.
- Robot hình người Unitree G1 thực hiện chuỗi kỹ thuật trượt ván (ollie, kickflip, manual) nhờ kết hợp học tăng cường chuyên biệt và chắt lọc hành vi sang chính sách tổng quát.
- SoLO điều khiển robot hình người bám theo quỹ đạo di chuyển từ 2-5 m/s chỉ bằng một điểm mục tiêu nhìn trước (single lookahead target), đạt tỷ lệ hoàn thành 90.6%.
- Kiến trúc CPG phân cấp ba lớp cho phép chuyển giao chính sách di chuyển và mang vác vật thể zero-shot trên nhiều hình thái robot có tính đối xứng.
- Phương pháp Earned-Authority Apprenticeship giúp robot hình người học lái xe điện một bánh tự cân bằng từ các quy tắc mờ trong sách hướng dẫn với tỷ lệ thành công trên 87%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người (chi tiết)|Điều khiển chuyển động và tự điều chỉnh cho Robot hình người — chi tiết]]

## Nguồn (5)
- [[2026-12-10_radar_Proprioceptive_Generalist_Huma|Proprioceptive Generalist Humanoid Skateboarding Trick Lines Distilled from Reference-Free Specialist RL Trick Policies]] · [link](https://arxiv.org/abs/2612.13867) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Hierarchical_Central_Pattern_G|Hierarchical Central Pattern Generators for Zero-Shot Multi-Task Transfer of Evolved Morphologies and Controllers]] · [link](https://arxiv.org/abs/2612.14470) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_From_a_Riders_Manual_to_Riding|From a Rider's Manual to Riding Like a Pro: Skill-Retaining Reinforcement Learning for a Humanoid on a Self-Balancing Wheel]] · [link](https://arxiv.org/abs/2612.14151) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SoLO_Single-lookahead_Latent_H|SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking]] · [link](https://arxiv.org/abs/2612.14127) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Large_Language_Models_Can_Edit|Large Language Models Can Edit Robot Policies in Weight Space]] · [link](https://arxiv.org/abs/2612.14417) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tương tác người - robot và giám sát thực thi mã điều khiển]]
- [[Radar — Điều khiển chuyển động và thao tác toàn thân cho robot dạng người]]
- [[Radar — Tương tác người - robot và tạo chính sách hành động liên tục]]
- [[Radar — Điều khiển Robot và Mô phỏng chuyển động]]
- [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người]]
- [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người (chi tiết)]]