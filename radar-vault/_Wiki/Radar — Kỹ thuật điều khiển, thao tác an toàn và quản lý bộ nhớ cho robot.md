---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- WrenchVLA
- CBF Filter
- RAEM
- SuperDynamics
- ThermoWeaver
- EXPLORE
updated: '2027-01-01'
status: draft
source_count: 9
---

# Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- WrenchVLA là mô hình Vision-Language-Action đầu tiên điều khiển trực tiếp lực/mô-men xoắn (wrench) ở đầu cuối thay vì chỉ dự đoán quỹ đạo vị trí.
- Bộ lọc an toàn CBF tích hợp ngay trong quá trình khử nhiễu (denoising-time) của mô hình Diffusion giúp tăng tỷ lệ thành công và an toàn lên 42.7%.
- Phương pháp Rehearse-Then-Act chạy thử chương trình của VLM trên bản sao số (digital twin) giúp tăng tỷ lệ thành công tác vụ chuỗi dài từ 13.3% lên 93.3%.
- Hệ thống RAEM bổ sung bộ nhớ tập theo ngữ nghĩa (episodic memory) kết hợp gán tín hiệu thưởng muộn (hindsight credit) cho robot thao tác chuỗi dài.
- Kiến trúc SuperDynamics huấn luyện VLM tạo ra chính sách ẩn dưới dạng phương trình vi phân thông thường (ODE) thời gian liên tục mà không cần lưới tần số cố định.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot (chi tiết)|Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot — chi tiết]]

## Nguồn (9)
- [[2026-12-09_radar_Never_Stop_Learning_Test-Time_|Never Stop Learning: Test-Time Reinforcement Learning for Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.12304) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Task-Level_Compute_Energy_of_A|Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study]] · [link](https://arxiv.org/abs/2612.12567) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_SuperDynamics_Learning_Implici|SuperDynamics: Learning Implicit Policies as Continuous-Time Action Functions]] · [link](https://arxiv.org/abs/2612.12251) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Safety-Aware_Diffusion_Policie|Safety-Aware Diffusion Policies via Denoising-Time CBF Filtering for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.12245) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Rehearse_Then_Act_Safe_Constra|Rehearse, Then Act: Safe, Constrained Long-Horizon Manipulation with a Digital Twin]] · [link](https://arxiv.org/abs/2612.12095) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RAEM_Retrieval-Aware_Episodic_|RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.12668) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_ThermoWeaver_Thermal_Data_Poli|ThermoWeaver: Thermal Data Policies for Task-Valid Manipulation Data]] · [link](https://arxiv.org/abs/2612.11780) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_WrenchVLA_Learning_Direct_Wren|WrenchVLA: Learning Direct Wrench Control from Motion Demonstrations]] · [link](https://arxiv.org/abs/2612.12116) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Visuo-Functional_Semantic_Anch|Visuo-Functional Semantic Anchors for Cross-Category Grasp Region Transfer between Construction Hand Tools]] · [link](https://arxiv.org/abs/2612.12425) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều khiển Robot và Mô phỏng Hành động trong Robot Học]]
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]
- [[Radar — Robot điều khiển và Điều hướng tự hành]]
- [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot]]
- [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA]]
- [[Radar — AI trong Robot Tự chủ (Physical AI) và Giao diện Người dùng (GUI Agents)]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA (chi tiết)]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]