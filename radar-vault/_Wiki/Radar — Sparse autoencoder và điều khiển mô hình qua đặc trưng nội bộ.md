---
aliases:
- sparse autoencoder
- activation steering
- introspection
- đặc trưng
- diễn giải
- Jacobian steering
- Qwen3
- chế độ suy nghĩ
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Độ tin cậy của đặc trưng SAE: mức 'chen chúc láng giềng' dự đoán đặc trưng nào ổn định thật [[2026-11-27_radar_Neighbor_Crowding_Predicts_Fea|nguồn]]; tách vai trò [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|diễn giải]] khỏi tái tạo [[2026-11-21_radar_Separating_Interpretability_an|nguồn]]; học thưa-sang-thưa xuyên lớp [[2026-11-27_radar_Sparse-to-Sparse_Feature_Learn|nguồn]]; học đặc trưng có mục tiêu bằng gradient và kích hoạt [[2026-11-21_radar_Gradients_for_Interventions_an|nguồn]].
- Điều khiển: steering trực giao với key để không làm hỏng suy luận và truy xuất [[2026-11-21_radar_Dont_Lose_Focus_Activation_Ste|nguồn]]; vùng năng lực còn là đích can thiệp sau lượng tử, tỉa không [[2026-11-24_radar_Structurally_Different_Functio|nguồn]].
- Tự [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|diễn giải]]: tách đặc trưng thành khái niệm (MonoQPM) [[2026-11-27_radar_MonoQPM_Splitting_Features_int|nguồn]]; huấn luyện năng lực tự quan sát bền vững (WaXup) [[2026-11-24_radar_WaXup_Weight_Averaging_of_Expe|nguồn]]; [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] chỉ bằng hình học biểu diễn [[2026-11-24_radar_Neural_Geometry_as_a_Learning_|nguồn]].
- Can thiệp kích hoạt ngắn ở một lớp (Jacobian steering, 25 hướng) khiến [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ|Qwen3]] ở chế độ không suy nghĩ chuyển sang suy luận kéo dài [[2026-12-03_radar_A_Brief_Write_Induces_Sustaine|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ (chi tiết)|Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ — chi tiết]]

## Nguồn (10)
- [[2026-12-03_radar_A_Brief_Write_Induces_Sustaine|A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes]] · [link](https://arxiv.org/abs/2612.02867) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Sparse-to-Sparse_Feature_Learn|Sparse-to-Sparse Feature Learning for Cross-Layer Analysis and Steering]] · [link](https://arxiv.org/abs/2611.33640) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Neighbor_Crowding_Predicts_Fea|Neighbor Crowding Predicts Feature Stability in Sparse Autoencoders]] · [link](https://arxiv.org/abs/2611.33182) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_MonoQPM_Splitting_Features_int|MonoQPM: Splitting Features into Concepts for Inherent Interpretability and Predictive Performance]] · [link](https://arxiv.org/abs/2611.33252) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_WaXup_Weight_Averaging_of_Expe|WaXup: Weight Averaging of Experts as Data Augmentation for Robust Introspection]] · [link](https://arxiv.org/abs/2611.27353) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Structurally_Different_Functio|Structurally Different, Functionally Persistent: Capability Regions Under Model Optimization]] · [link](https://arxiv.org/abs/2611.27445) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Neural_Geometry_as_a_Learning_|Neural Geometry as a Learning Signal]] · [link](https://arxiv.org/abs/2611.26832) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Separating_Interpretability_an|Separating Interpretability and Reconstruction in Sparse Autoencoders]] · [link](https://arxiv.org/abs/2611.25165) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Gradients_for_Interventions_an|Gradients for Interventions and Activation Values for Detection: Targeted Feature Learning in Language Models]] · [link](https://arxiv.org/abs/2609.32355) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Dont_Lose_Focus_Activation_Ste|Don't Lose Focus: Activation Steering via Key-Orthogonal Projections]] · [link](https://arxiv.org/abs/2605.06342) · 📅 Fri, 20 Nov 2026 00:00:00 -0500