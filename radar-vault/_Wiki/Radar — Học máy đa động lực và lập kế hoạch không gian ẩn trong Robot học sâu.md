---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SparseSpec
- Kerl
- UniTra
- VALP
- WBC-Agent
- Tabular TD
- Humanoid Control
- World Models
updated: '2026-12-23'
status: draft
source_count: 6
---

# Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- SparseSpec tăng tốc mô hình Vision-Language-Action (VLA) lên 3,12 lần nhờ giải mã suy đoán dư thừa (speculative decoding) và giữ giao diện suy luận ngắn gọn, đạt 91,0% thành công trên LIBERO-90.
- UniTra học biểu diễn chuyển trạng thái thống nhất qua cả 3 dạng động lực học (tiến, đảo ngược và lùi) cho mô hình thế giới ẩn (latent world models).
- VALP kết hợp học tăng cường phân cấp với lập kế hoạch không gian ẩn theo mô hình thế giới, loại bỏ nhu cầu huấn luyện bộ điều khiển cấp thấp.
- WBC-Agent tích lũy 200 kỹ năng điều khiển toàn thân (Locomotion & Manipulation) cho robot hình người qua 1.300 giờ tự cải tiến trong môi trường mô phỏng.
- Lý thuyết Kerl chứng minh việc nhúng Kernel Mean Embedding vào Actor-Critic giúp mở rộng tầm nhìn dự báo mục tiêu của mạng sâu, đạt hiệu năng gấp 100 lần trên các bài toán JaxGCRL.
- Chứng minh toán học khẳng định thuật toán Tabular TD bản chất là quá trình giảm sai số Bellman tuyệt đối có trọng số dừng (stationary-weighted absolute Bellman error).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu (chi tiết)|Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu — chi tiết]]

## Nguồn (6)
- [[2026-12-23_radar_Which_Embodied_Reasoning_Field|Which Embodied Reasoning Fields Matter? An Intervention-Guided Compact Textual Interface for VLAs]] · [link](https://arxiv.org/abs/2612.32213) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_goals_are_ahead_Kerl_Kern|What goals are ahead? Kerl: Kernel Mean Embedding to scale RL]] · [link](https://arxiv.org/abs/2612.31531) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_UniTra_Learning_Unified_Transi|UniTra: Learning Unified Transition Representations for Latent World Models]] · [link](https://arxiv.org/abs/2612.31430) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Planning_with_Value-Aware_Lear|Planning with Value-Aware Learned Goals for Hierarchical Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.31641) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_WBC-Agent_Scaling_Self-Improvi|WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control]] · [link](https://arxiv.org/abs/2612.32725) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Tabular_TD_Descends_the_Absolu|Tabular TD Descends the Absolute Bellman Error]] · [link](https://arxiv.org/abs/2612.31756) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real]]
- [[Radar — Mô hình thế giới và học chính sách ẩn cho robot]]
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]