---
source_count: 20
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-13
---

# Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]] · 20 nguồn · 🗓 2026-12-13

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp)

*   **Nghiên cứu về AI thể hóa và Agent tự hành:**
    *   Nghiên cứu về AI thể hóa ([[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới|Embodied AI]]) và agent tự hành tập trung vào việc mô hình hóa môi trường và quản lý bộ nhớ dài hạn.
    *   Lĩnh vực robot đang chuyển dịch mạnh mẽ sang việc sử dụng các mô hình thế giới làm nền tảng điều khiển. Các nghiên cứu (1, 2, 4, 7) cho thấy việc kết hợp dữ liệu hình ảnh, video và các token vật lý (như tiếp xúc bề mặt) giúp robot dự đoán trạng thái tương lai chính xác hơn.
    *   Khung W2P đề xuất mô hình thế giới theo trạng thái tác vụ (Task-State World Model) kết hợp module Dual-Evidence Decision Fusion để tổng hợp thông tin tiến trình và ngữ cảnh thị giác, giúp khắc phục hạn chế của các mô hình thế giới chỉ tập trung vào biến đổi môi trường.
    *   Các mô hình như Awomo-0.5 và DuoWAM đạt tỷ lệ thành công cao trên các benchmark như LIBERO-Plus và RoboCasa.

*   **Kỹ thuật điều khiển và xử lý lỗi:**
    *   Đối với các chính sách VLA dạng flow, DuAG ứng dụng truy xuất Hopfield để làm sắc nét chú ý chéo văn bản và điều chỉnh tính bất đối xứng của tự chú ý, cải thiện tỷ lệ thành công của robot GR00T N1.7 trước các nhiễu loạn.
    *   Các nhà nghiên cứu đang giải quyết bài toán "điểm mù" trong thao tác tinh vi bằng cách sử dụng cảm biến dToF (6) và cải thiện khả năng phục hồi khi gặp lỗi (12).
    *   Việc chuyển đổi kỹ năng giữa các robot có hình thái khác nhau (8) đang trở nên hiệu quả hơn nhờ các tác nhân LLM tự động chỉnh sửa trọng số mạng thần kinh.

*   **Bộ nhớ, mô phỏng và tư duy:**
    *   Ở mảng bộ nhớ dài hạn, DUNE giải quyết vấn đề các kết luận phụ thuộc (derived memories) bị sai lệch khi thông tin gốc thay đổi bằng cách lan truyền cập nhật trên đồ thị phụ thuộc, đạt mức cải thiện F1 trung bình 9,6 điểm trên bộ benchmark DRM-bench (3.200 kịch bản).
    *   CALICO khắc phục sai số quá tự tin khi ghép nối các mô hình thế giới chuyên biệt bằng cách tổng hợp phân phối sai số thay vì dự đoán điểm, giúp giảm hối tiếc (regret) theo hàm logarit.
    *   Các framework như FireNav (11) và RoboEscape (10) cung cấp [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|môi trường mô phỏng]] thực tế để kiểm tra khả năng tư duy đa bước (System 2) của robot.

## Nguồn (20)
- [[2026-12-09_radar_Exploring_Visual_Representatio|Exploring Visual Representations for World-Action Models]] · [link](https://arxiv.org/abs/2612.12528) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_DuoWAM_Dual-Level_Predictive_R|DuoWAM: Dual-Level Predictive Representation Learning for Robot Manipulation]] · [link](https://arxiv.org/abs/2612.12636) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Contact_as_a_Unified_World-Mod|Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction]] · [link](https://arxiv.org/abs/2612.12429) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Bridging_the_Near-Field_Blind_|Bridging the Near-Field Blind Spot: Phase-Selective Geometric Guidance for Dexterous VLAs]] · [link](https://arxiv.org/abs/2612.12606) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Awomo-05_Technical_Report|Awomo-0.5 Technical Report]] · [link](https://arxiv.org/abs/2612.11741) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_AgentMimic_Cross-Embodiment_Tr|AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing]] · [link](https://arxiv.org/abs/2612.12289) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_RoboEscape_A_Physical_Escape-R|RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs]] · [link](https://arxiv.org/abs/2612.14646) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_FireNav_A_Physics-Grounded_Ben|FireNav: A Physics-Grounded Benchmark for Cooperative Multi-Agent Navigation in Dynamic Indoor Fire Environments]] · [link](https://arxiv.org/abs/2612.12106) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Efficient_Online_Anomaly_Recov|Efficient Online Anomaly Recovery from Memory for Robotic Systems]] · [link](https://arxiv.org/abs/2612.12156) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Adaptive_Sensing_for_Cooperati|Adaptive Sensing for Cooperative Multi-Agent Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.14359) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Adaptive_Policy_Orchestration_|Adaptive Policy Orchestration Across Temporal Boundaries in BVR Air-Combat Simulation]] · [link](https://arxiv.org/abs/2612.14393) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Distributional_value_gradients|Distributional value gradients for stochastic environments]] · [link](https://arxiv.org/abs/2601.20071) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Bridging_Optimism_and_Pessimis|Bridging Optimism and Pessimism via Optimization: A Unified Framework for Online and Offline RL]] · [link](https://arxiv.org/abs/2305.18258) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Augmented_Lagrangian_Method_fo|Augmented Lagrangian Method for Last-Iterate Convergence for Constrained MDPs]] · [link](https://arxiv.org/abs/2605.11694) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_A_Survey_of_Expectation-Maximi|A Survey of Expectation-Maximization Methods for Policy Optimization in Deep Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.11873) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_How_would_you_like_intelligenc|How would you like intelligence in your robots? Interdisciplinary perspectives on intelligent machines - Proceedings]] · [link](https://arxiv.org/abs/2612.02469) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_From_World_Dynamics_to_Task_Pr|From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making]] · [link](https://arxiv.org/abs/2612.03548) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DuAG_Dual-Path_Hopfield_Attent|DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.03855) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DUNE_Keeping_Derived_Memories_|DUNE: Keeping Derived Memories Consistent with Changing Facts]] · [link](https://arxiv.org/abs/2612.03740) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CALICO_Why_Planning_Agents_Bec|CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models]] · [link](https://arxiv.org/abs/2612.03945) · 📅 Thu, 03 Dec 2026 00:00:00 -0500