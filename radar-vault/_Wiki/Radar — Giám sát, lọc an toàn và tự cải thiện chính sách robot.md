---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- HARP
- EXSM
- ESIMoF
- APE
- DRIVE
- Principal Policy Refinement
- FCI-F
updated: '2026-12-21'
status: draft
source_count: 7
---

# Giám sát, lọc an toàn và tự cải thiện chính sách robot

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- EXSM biên dịch mô hình tự nhận thức vật lý (physical self-model) từ file URDF và luật vật lý, giảm sai số RMSE từ 4.0 lần đến 5.4 lần trên các VLA gốc.
- HARP ứng dụng VLM để suy ngẫm (hindsight reflection) về các lỗi thao tác của robot, tự động rút ra bài học và tinh chỉnh chính sách cấp cao.
- APE (Agentic Progress Estimation) phối hợp 3 agent VLM chuyên biệt để chẩn đoán chính xác thất bại của robot về thời gian (When), lý do (Why) và vị trí thử lại (Where).
- ESIMoF lọc và tinh chỉnh chuyển động của tay máy đa khớp ngoại tuyến, đảm bảo không va chạm và không vượt giới hạn hình học/động học.
- DRIVE cung cấp giới hạn độ hối hận (regret bound) với độ tin cậy cao giúp các nhóm kỹ thuật đưa ra quyết định có nên triển khai chính sách robot ra thực tế hay cần thử nghiệm thêm.
- Principal Policy Refinement (PPR) cho phép tinh chỉnh chất lượng hành vi robot ở thời điểm triển khai thông qua hệ số tỷ lệ mà không cần huấn luyện lại.
- FCI-F khóa/mở khóa linh hoạt các module bộ nhớ ngữ cảnh để tránh ghi đè các mô hình đang hoạt động chính xác khi thích ứng trực tuyến.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot (chi tiết)|Giám sát, lọc an toàn và tự cải thiện chính sách robot — chi tiết]]

## Nguồn (7)
- [[2026-12-10_radar_Ranking_Is_Not_Deciding_Anytim|Ranking Is Not Deciding: Anytime Regret Guarantees for Robot Policy Deployment]] · [link](https://arxiv.org/abs/2612.13815) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Principal_Policy_Refinement|Principal Policy Refinement]] · [link](https://arxiv.org/abs/2612.14365) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Locking_and_Unlocking_Modules_|Locking and Unlocking Modules: Contextual Inference From Motor Learning for Adaptive Agents]] · [link](https://arxiv.org/abs/2612.14069) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HARP_Hindsight_Reflection_Auto|HARP: Hindsight Reflection Autonomously Improves Robot Policies]] · [link](https://arxiv.org/abs/2612.13865) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_EXSM_A_Compiled_Physical_Self-|EXSM: A Compiled Physical Self-Model Framework for Embodied Foundation Models]] · [link](https://arxiv.org/abs/2612.14455) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_ESIMoF_Embodied_Safety-Informe|ESIMoF: Embodied Safety-Informed Motion Filtering for Robot Manipulators]] · [link](https://arxiv.org/abs/2612.14562) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Agentic_Progress_Estimation_fo|Agentic Progress Estimation for Robotic Tasks]] · [link](https://arxiv.org/abs/2612.13848) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tự học và tiến hoá kỹ năng robot qua ngữ cảnh]]
- [[Radar — Định vị xe tự hành và mô phỏng lái xe]]
- [[Radar — Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]
- [[Radar — Agent robot di động và định hướng trong môi trường không gian]]