---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real]] · 7 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Tổng hợp các nghiên cứu về mô phỏng, kỹ thuật điều khiển và thu hẹp khoảng cách Sim-to-Real:
- WSP (Bài 11) đưa ra hướng đi mới cho việc sửa lỗi chính sách khi triển khai thực tế. Thay vì finetune nguy hiểm trên robot thực hoặc huấn luyện lại sim, LLM đọc dữ liệu log để hiểu sự lệch chuẩn vật lý và chỉnh sửa trực tiếp trọng số mạng ([[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người|weight-space editing]]). Phương pháp vượt qua mọi baseline trên 16 tác vụ thao tác và tăng 79% thành công trên robot [[Radar — Mô hình hóa vật lý C-PHAST và tương tác 3D Gaussian Splatting (3DGS)|Boston Dynamics Spot]].
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|PACE-GRPO]] (Bài 12) giải quyết bài toán khám phá không gian chiều cao của mô hình diffusion trong học máy tăng cường (RL). Nhờ phân bổ nhiễu theo cửa sổ thời gian và giữ tính nhất quán giữa các đoạn hành động (chunks), [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|PACE-GRPO]] vượt trội hơn hẳn các phương pháp RL cho robot hiện có trên RoboCasa, LIBERO-Plus và DexSuite.
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|RISC-3D]] (Bài 14) biến các bản quét 3DGS tĩnh thành môi trường mô phỏng vật lý hỗ trợ định dạng MJCF/USD. Hệ thống phân tách vật thể thành các thành phần cứng, khớp nối hoặc gắn tường, giải quyết va chạm để chính sách thao tác có thể huấn luyện trực tiếp trên môi trường thực tế được tái tạo.
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|RePract]] (Bài 15) xử lý các thất bại tinh vi trong lắp ráp chính xác. Bằng cách dùng dữ liệu kiểm tra laser để xác định sai lệch hình học và chọn mô hình mô phỏng tương ứng, [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|RePract]] cho phép agent lập trình tự luyện tập các kịch bản sửa lỗi và tự động cải thiện qua các vòng lặp Sim-to-Real.
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real|ReCaP]] (Bài 34) thay đổi quy luật [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|chi phí suy luận]] của LLM trong điều khiển robot. Bằng việc chạy code đã biên dịch dưới sự giám sát của Zero-token Coded Monitor (CaM) và chỉ gọi LLM khi có sự cố bất ngờ (Single-Event Upsets), ReCaP giữ nguyên tốc độ và độ tin cậy trong điều kiện bình thường nhưng đảm bảo khả năng phục hồi cao.
- Tính toán động lực học (Bài 3, Bài 13): Bài 3 đưa ra thuật toán đệ quy tính đạo hàm cấp hai của động lực học vật thể rắn mà không cần tạo tensor đầy đủ $O(Nd^2)$, giúp tính toán nhanh hơn 60 lần cho forward dynamics. Bài 13 xây dựng bộ dự đoán Koopman song tuyến tính toán đóng độ nhạy đầu ra theo thời gian lag mà không cần backpropagation.

---

## Nguồn (7)
- [[2026-12-15_radar_Second-Order_Rigid-Body_Dynami|Second-Order Rigid-Body Dynamics Derivatives: A Recursive Method for the Vector-Tensor Product]] · [link](https://arxiv.org/abs/2612.17758) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Sim-to-Real_Policy_Repair_usin|Sim-to-Real Policy Repair using Weight-Space Programming]] · [link](https://arxiv.org/abs/2612.17806) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Rethinking_Exploration_in_Onli|Rethinking Exploration in Online RL with Diffusion-Based Robot Policies]] · [link](https://arxiv.org/abs/2612.17766) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Recovering_Variable-Level_Sens|Recovering Variable-Level Sensitivities in Controlled Koopman Models]] · [link](https://arxiv.org/abs/2612.17788) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_RISC-3D_Reconstructing_Interac|RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures]] · [link](https://arxiv.org/abs/2612.18343) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Practice_to_Recover_Learn_to_P|Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice]] · [link](https://arxiv.org/abs/2612.18043) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ReCaP_Resumable_Code_as_Policy|ReCaP: Resumable Code as Policy with On-Demand LLM Recovery]] · [link](https://arxiv.org/abs/2612.17848) · 📅 Mon, 14 Dec 2026 00:00:00 -0500