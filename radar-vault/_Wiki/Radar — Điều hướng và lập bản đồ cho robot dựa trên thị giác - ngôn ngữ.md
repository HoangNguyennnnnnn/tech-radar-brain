---
type: note
aliases:
- SAGE-Map
- ST2Nav
- SAFARI
- RPGNav
- TERN
- Vision-Language Navigation
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-21'
---

# Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- SAGE-Map đề xuất cơ chế đề xuất-xác minh không cần huấn luyện (training-free) kết hợp SLAM và [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] thị giác-ngôn ngữ, cắt giảm một nửa sai số quỹ đạo trên EuRoC-MH.
- ST2Nav kết hợp lý luận thời gian với lập kế hoạch không gian đồ thị (ST-GASA), giải quyết sự khác biệt giữa thứ tự phát hiện đầu tiên và quan sát cuối cùng trong điều hướng VLN.
- SAFARI cải thiện ObjectNav bằng cách nhóm các vật thể theo vùng chức năng (functional regions) và tái quan sát từ góc nhìn gần dưới sự hướng dẫn của VLM.
- RPGNav tận dụng chuỗi hành trình tham chiếu thông qua RP-DAgger và RP-Planner, tăng độ trung thực bám đường và thử nghiệm thành công trên humanoid Unitree G1.
- TERN tách biệt suy luận ngữ nghĩa với thực thi hình học, giúp đạt tỷ lệ thành công 87.8% (R2R-CE) và 93.9% (RxR-CE) mà không cần huấn luyện bổ sung, giảm 62% lượng gọi công cụ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ (chi tiết)|Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ — chi tiết]]

## Nguồn (5)
- [[2026-12-15_radar_Training-Free_Open-Vocabulary_|Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification]] · [link](https://arxiv.org/abs/2612.17922) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ST2Nav_Learning_Spatio-Tempora|ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation]] · [link](https://arxiv.org/abs/2612.18219) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_SAFARI_Target-Adaptive_Search_|SAFARI: Target-Adaptive Search over Functional Regions for Zero-Shot Object Navigation]] · [link](https://arxiv.org/abs/2612.18237) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_RPGNav_Reference-Route_Progres|RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation]] · [link](https://arxiv.org/abs/2612.18229) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_TERN_Training-Free_Interaction|TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation]] · [link](https://arxiv.org/abs/2612.18284) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training]]
- [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)]]
- [[Radar — Hệ thống điều hướng địa hình tự chủ ZETA-NAV sử dụng VLM và LiDAR]]
- [[Radar — Agent robot di động và định hướng trong môi trường không gian]]