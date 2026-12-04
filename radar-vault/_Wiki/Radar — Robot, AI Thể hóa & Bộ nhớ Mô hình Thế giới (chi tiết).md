---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]] · 5 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nghiên cứu về AI thể hóa ([[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới|Embodied AI]]) và agent tự hành tập trung vào việc mô hình hóa môi trường và quản lý bộ nhớ dài hạn. Khung W2P đề xuất mô hình thế giới theo trạng thái tác vụ (Task-State World Model) kết hợp module Dual-Evidence Decision Fusion để tổng hợp thông tin tiến trình và ngữ cảnh thị giác, giúp khắc phục hạn chế của các mô hình thế giới chỉ tập trung vào biến đổi môi trường. Đối với các chính sách VLA dạng flow, DuAG ứng dụng truy xuất Hopfield để làm sắc nét chú ý chéo văn bản và điều chỉnh tính bất đối xứng của tự chú ý, cải thiện tỷ lệ thành công của robot GR00T N1.7 trước các nhiễu loạn. Ở mảng bộ nhớ dài hạn, DUNE giải quyết vấn đề các kết luận phụ thuộc (derived memories) bị sai lệch khi thông tin gốc thay đổi bằng cách lan truyền cập nhật trên đồ thị phụ thuộc, đạt mức cải thiện F1 trung bình 9,6 điểm trên bộ benchmark DRM-bench (3.200 kịch bản). Ngoài ra, CALICO khắc phục sai số quá tự tin khi ghép nối các mô hình thế giới chuyên biệt bằng cách tổng hợp phân phối sai số thay vì dự đoán điểm, giúp giảm hối tiếc (regret) theo hàm logarit.

---

## Nguồn (5)
- [[2026-12-04_radar_How_would_you_like_intelligenc|How would you like intelligence in your robots? Interdisciplinary perspectives on intelligent machines - Proceedings]] · [link](https://arxiv.org/abs/2612.02469) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_From_World_Dynamics_to_Task_Pr|From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making]] · [link](https://arxiv.org/abs/2612.03548) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DuAG_Dual-Path_Hopfield_Attent|DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.03855) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DUNE_Keeping_Derived_Memories_|DUNE: Keeping Derived Memories Consistent with Changing Facts]] · [link](https://arxiv.org/abs/2612.03740) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CALICO_Why_Planning_Agents_Bec|CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models]] · [link](https://arxiv.org/abs/2612.03945) · 📅 Thu, 03 Dec 2026 00:00:00 -0500