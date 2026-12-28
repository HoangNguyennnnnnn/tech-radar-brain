---
type: note
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-28'
---

# Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ]] · 5 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Nghiên cứu về điều hướng dựa trên thị giác và ngôn ngữ (VLN) đang chuyển dịch sang việc kết hợp bộ nhớ không gian - thời gian và tối ưu hóa việc gọi mô hình:
- SAGE-Map (Bài 1) giải quyết mâu thuẫn giữa độ chính xác hình học 3D và ngữ nghĩa mở rộng thông qua hệ thống tách biệt. Dữ liệu SLAM cung cấp vị trí/độ sâu, kết hợp cơ chế kiểm tra chéo ngữ nghĩa nhằm tự sửa lỗi trôi vị trí (pose drift) trên [[Radar — Điều khiển và định vị thiết bị bay không người lái (UAV)|TartanAir]] và EuRoC-MH, đồng thời phát hành bộ [[Radar — AI cho cộng đồng — sơ tán cháy rừng và hỗ trợ an ninh lương thực|dữ liệu công]] viên công cộng tích hợp nhãn ngữ nghĩa.
- [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ|ST2Nav]] (Bài 4) giải quyết việc trùng lặp điểm quan sát khi robot khám phá và quay lại lộ trình. Thông qua Masked Temporal Relation Recovery (MTR), ST2Nav nhúng các khoảng thời gian mềm vào cơ chế tự chú ý Spatio-Temporal Graph-Aware Self-Attention (ST-GASA), nâng cao hiệu quả điều hướng trên R2R-CE và robot thực tế.
- [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ|SAFARI]] (Bài 6) tập trung vào zero-shot ObjectNav bằng cách gom nhóm các vật thể có chung chức năng thành các vùng ngữ nghĩa. Chiến lược kiểm tra lại điểm dừng giúp robot tìm thấy vật thể nhỏ bị bỏ qua trong lần duyệt đầu, nâng cao chỉ số SPL vượt trội trên HM3D-OVON, HM3D-v1 và HM3D-v2.
- RPGNav (Bài 7) giải quyết hạn chế của việc học từng bước (step-wise supervision) bằng cách đưa giám sát giai đoạn tuyến đường (route-stage supervision) vào mạng đồ thị không gian. Được triển khai thực tế trên robot hình người Unitree G1, RPGNav giúp robot bám sát tuyến đường định sẵn tốt hơn.
- TERN (Bài 30) giới thiệu kiến trúc agentic navigation tách biệt suy luận ngữ nghĩa khỏi thực thi hình học. Chỉ với 1 mô hình VLM tổng quát điều khiển chọn đích ảnh (image-space target selection) và bộ thực thi hình học tầm thấp, TERN cắt giảm 43% token đầu vào và 62% số lần gọi công cụ so với giao diện tối thiểu.

---

## Nguồn (5)
- [[2026-12-15_radar_Training-Free_Open-Vocabulary_|Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification]] · [link](https://arxiv.org/abs/2612.17922) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ST2Nav_Learning_Spatio-Tempora|ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation]] · [link](https://arxiv.org/abs/2612.18219) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_SAFARI_Target-Adaptive_Search_|SAFARI: Target-Adaptive Search over Functional Regions for Zero-Shot Object Navigation]] · [link](https://arxiv.org/abs/2612.18237) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_RPGNav_Reference-Route_Progres|RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation]] · [link](https://arxiv.org/abs/2612.18229) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_TERN_Training-Free_Interaction|TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation]] · [link](https://arxiv.org/abs/2612.18284) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ Robot và Điều khiển tự hành]]