---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-16'
status: draft
source_count: 9
---

# Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kỹ thuật điều khiển, thao tác an toàn và quản lý bộ nhớ cho robot]] · 9 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Nhiều nghiên cứu mới tập trung nâng cao năng lực thao tác vật lý phức tạp và đảm bảo an toàn cho robot. *WrenchVLA* giải quyết khoảng trống trong điều khiển lực bằng cách sử dụng không gian hành động hoàn toàn là lực/mô-men xoắn, huấn luyện qua mô hình động học robot khả vi dựa trên dữ liệu mẫu chuyển động sẵn có. Để đảm bảo an toàn vật lý khi tránh vật cản, phương pháp lọc CBF trực tiếp trong quá trình khử nhiễu của chính sách Diffusion giúp điều hướng lại quỹ đạo mà không cần huấn luyện lại mô hình.

Đối với các tác vụ chuỗi dài có ràng buộc không gian–thời gian, *Rehearse, Then Act* cho phép robot kiểm thử kế hoạch do VLM tạo ra trên mô hình bản sao số (digital twin) trước khi thi công thực tế, giúp loại bỏ các kế hoạch bất khả thi và nâng tỷ lệ thành công lên 93.3%. Để ghi nhớ các sự kiện đã khuất tầm nhìn, *RAEM* xây dựng chỉ mục ngữ nghĩa nhẹ từ các khung hình chính kết hợp thuật toán RL gán thưởng muộn khi thông tin lưu trữ được truy xuất thành công. Ngoài ra, *ThermoWeaver* ứng dụng MLLM để tạo dữ liệu thao tác hợp lệ dựa trên mô phỏng nhiệt độ contact thực tế, và *VF-Anchors* giúp chuyển giao vùng gắp dụng cụ cầm tay giữa các vật thể cùng chức năng nhưng khác hình dạng với tỷ lệ thành công 12/12 lượt thử.

---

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
- [[Radar — Robot điều khiển và Điều hướng tự hành]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]