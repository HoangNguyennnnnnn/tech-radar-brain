---
type: note
aliases:
- Sim-to-Real
- Weight-Space Programming
- PACE-GRPO
- RISC-3D
- RePract
- ReCaP
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2027-01-02'
---

# Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- WSP (Weight-Space Programming) dùng LLM suy luận sự thay đổi động lực học để chỉnh sửa trực tiếp trọng số mạng mà không cần lan truyền ngược, nâng tỷ lệ thành công trên Spot thêm 79%.
- PACE-GRPO cấu trúc không gian khám phá RL theo 3 chiều (nhiễu đầu ra, nhiễu thời gian đồng nhất, cửa sổ khám phá), tối ưu hiệu quả chính sách robot dạng diffusion.
- RISC-3D chuyển đổi cảnh quét 3D Gaussian Splatting (3DGS) thành [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|môi trường mô phỏng]] vật lý tương tác, đạt tỷ lệ tái tạo 83% vật thể và 98.1% ổn định dưới trọng lực.
- RePract tạo vòng lặp tự cải thiện kỹ năng phục hồi lắp ráp (assembly recovery) từ thực tế sang mô phỏng, tăng tỷ lệ thành công từ 52.3% lên 71.7%.
- ReCaP kết hợp giữa Code-as-Policy (chạy nhanh, chi phí bằng 0) với sự hỗ trợ của LLM khi xảy ra sự cố khẩn cấp, giúp tối ưu [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|chi phí suy luận]] theo tần suất lỗi.
- Thuật toán đệ quy tính tích vector-tensor cho đạo hàm động lực học vật thể rắn cấp 2 (Bài 3) giúp tăng tốc 16-60 lần trên robot Talos 50-DoF; mô hình [[Radar — Robot điều khiển và Điều hướng tự hành|Koopman]] song tuyến (Bài 13) cho phép phân tích độ nhạy biến đầu ra trực tiếp từ trọng số.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real (chi tiết)|Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real — chi tiết]]

## Nguồn (7)
- [[2026-12-15_radar_Second-Order_Rigid-Body_Dynami|Second-Order Rigid-Body Dynamics Derivatives: A Recursive Method for the Vector-Tensor Product]] · [link](https://arxiv.org/abs/2612.17758) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Sim-to-Real_Policy_Repair_usin|Sim-to-Real Policy Repair using Weight-Space Programming]] · [link](https://arxiv.org/abs/2612.17806) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Rethinking_Exploration_in_Onli|Rethinking Exploration in Online RL with Diffusion-Based Robot Policies]] · [link](https://arxiv.org/abs/2612.17766) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Recovering_Variable-Level_Sens|Recovering Variable-Level Sensitivities in Controlled Koopman Models]] · [link](https://arxiv.org/abs/2612.17788) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_RISC-3D_Reconstructing_Interac|RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures]] · [link](https://arxiv.org/abs/2612.18343) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Practice_to_Recover_Learn_to_P|Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice]] · [link](https://arxiv.org/abs/2612.18043) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ReCaP_Resumable_Code_as_Policy|ReCaP: Resumable Code as Policy with On-Demand LLM Recovery]] · [link](https://arxiv.org/abs/2612.17848) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đào tạo và Tối ưu hóa AI Agent trong Điều khiển Robot]]
- [[Radar — Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu]]
- [[Radar — Mô hình thế giới và học chính sách ẩn cho robot]]
- [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển]]
- [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]