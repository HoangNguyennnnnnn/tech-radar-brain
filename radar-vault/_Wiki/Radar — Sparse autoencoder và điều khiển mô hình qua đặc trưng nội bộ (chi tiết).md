---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

9 bài arXiv về [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] nội bộ của mô hình và cách dùng chúng để hiểu, điều khiển.

- Học [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] thưa-sang-thưa (mở rộng SAE) cho phân tích và điều khiển mô hình xuyên lớp. [[2026-11-27_radar_Sparse-to-Sparse_Feature_Learn|nguồn]]
- Mức 'chen chúc láng giềng' dự đoán [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] nào của [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|sparse autoencoder]] là ổn định thật hay chỉ là sản phẩm của khởi tạo. [[2026-11-27_radar_Neighbor_Crowding_Predicts_Fea|nguồn]]
- MonoQPM: tách [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] thành khái niệm để mô hình tự diễn giải được mà vẫn dự đoán tốt. [[2026-11-27_radar_MonoQPM_Splitting_Features_int|nguồn]]
- WaXup: trung bình trọng số các expert làm tăng cường dữ liệu để huấn luyện năng lực tự quan sát (introspection) bền vững. [[2026-11-24_radar_WaXup_Weight_Averaging_of_Expe|nguồn]]
- 'Khác cấu trúc, bền chức năng': vùng tham số gắn với một năng lực có còn là đích can thiệp hiệu quả sau khi tối ưu mô hình (lượng tử, tỉa…) không. [[2026-11-24_radar_Structurally_Different_Functio|nguồn]]
- Hình học thần kinh làm tín hiệu học: [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] Llama-3.1-8B chỉ dựa trên cấu trúc hình học của biểu diễn, không cần giám sát đầu ra. [[2026-11-24_radar_Neural_Geometry_as_a_Learning_|nguồn]]
- Tách vai trò diễn giải và tái tạo trong [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|sparse autoencoder]], vì một biểu diễn thưa duy nhất phải gánh cả hai. [[2026-11-21_radar_Separating_Interpretability_an|nguồn]]
- Gradient cho can thiệp, giá trị kích hoạt cho phát hiện: học [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] có mục tiêu trong mô hình ngôn ngữ thay cho [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|sparse autoencoder]] chung. [[2026-11-21_radar_Gradients_for_Interventions_an|nguồn]]
- [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Activation steering]] bằng phép chiếu trực giao với key để không 'mất tập trung' — steering thường làm giảm suy luận và truy xuất vì định tuyến lại attention. [[2026-11-21_radar_Dont_Lose_Focus_Activation_Ste|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về điều khiển chế độ suy luận qua kích hoạt nội bộ.

- Can thiệp kích hoạt ngắn ở một lớp transformer ([[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Jacobian steering]], 25 hướng) khiến Qwen3 ở chế độ không suy nghĩ chuyển sang suy luận kéo dài [[2026-12-03_radar_A_Brief_Write_Induces_Sustaine|nguồn]]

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