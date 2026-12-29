---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-27
---

# Học chính sách và tự động tạo dữ liệu điều khiển Visuomotor cho Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học chính sách và tự động tạo dữ liệu điều khiển Visuomotor cho Robot]] · 6 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Việc thu thập dữ liệu điều khiển robot qua thao tác từ xa ([[Radar — Thu thập Dữ liệu và Chuyển giao Động học Robot|teleoperation]]) tốn nhiều chi phí. CodeMotion giải quyết vấn đề này bằng cách dùng LLM Agent lập trình kết hợp các clip chuyển động của người thành chương trình chạy trên bộ theo dõi toàn thân, giúp chính sách huấn luyện đạt hiệu năng ngang bằng hoặc vượt trội dữ liệu teleoperation gốc. Ego-LAM hỗ trợ hướng đi này bằng cách liên kết hành động từ video người thật vào không gian mã hành động (action codes) có thể thực thi được của robot qua VQ-VAE.

Về học biểu diễn và thích ứng, MXI-RoboICL tối ưu hóa học trong ngữ cảnh (in-context learning) bằng cách ghi chú vị trí ngón tay và tọa độ 3D trực tiếp lên ảnh cổ tay robot. Khung Canonical Observation Pretraining chuyển đổi tính thay đổi góc nhìn camera thành phép xoay trong SO(3), hỗ trợ chính sách visuomotor chống chịu tốt với sự thay đổi vị trí đặt camera. Cuối cùng, khung DAPR và ý niệm Open-Ended Capability Expansion (OCE) mở rộng khả năng tự cập nhật phần mềm và điều chỉnh lực điều khiển toàn thân của robot dựa trên các đặc tính vật lý ẩn như mật độ vật thể.

---

## Nguồn (6)
- [[2026-12-23_radar_MXI-RoboICL_Geometry-Aware_Emb|MXI-RoboICL: Geometry-Aware Embodied In-Context Learning]] · [link](https://arxiv.org/abs/2612.31854) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Ego-LAM_Learning_Action-Ground|Ego-LAM: Learning Action-Grounded Latent Actions from Egocentric Human Videos for Robot Manipulation]] · [link](https://arxiv.org/abs/2612.32128) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_CodeMotion_Agentic_Teleop-Free|CodeMotion: Agentic, Teleop-Free Humanoid Loco-Manipulation Data Generation with Human Motion Priors]] · [link](https://arxiv.org/abs/2612.32134) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Canonical_Observation_Pretrain|Canonical Observation Pretraining for Visuomotor Control]] · [link](https://arxiv.org/abs/2612.31736) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Open-Ended_Capability_Expansio|Open-Ended Capability Expansion for Robots with General-Purpose Agents]] · [link](https://arxiv.org/abs/2612.40243) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Density-Aware_Policy_Adaptatio|Density-Aware Policy Adaptation for Reference-Guided Whole-Body Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.32859) · 📅 Tue, 22 Dec 2026 00:00:00 -0500