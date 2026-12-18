---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 4
---

# Thiết kế cấu trúc và động cơ actuator cho robot mềm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thiết kế cấu trúc và động cơ actuator cho robot mềm]] · 4 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Lĩnh vực robot mềm và vật liệu thông minh đang tiến triển nhờ các cơ chế kích hoạt (actuation) mới cùng công cụ thiết kế tự động bằng AI. Trong mảng robot sóng âm vi mô, nghiên cứu về bong bóng khí cho thấy việc bổ sung gờ chắn và vỏ bọc partial shells giúp phá vỡ tính đối xứng của trường âm, tạo ra lực chuyển động định hướng; việc phân bố bong bóng trên nhiều thanh song song giúp tránh hiện tượng triệt tiêu dao động khi quy mô mảng tăng lên. Ở mảng thiết bị đeo, động cơ dạng ống phẳng cho phép điều khiển góc uốn quần áo thông minh linh hoạt dưới các phương thức cung cấp khí nén tối ưu. Đối với môi trường lưỡng cư, động cơ chứa chất lỏng HFE-71DE tận dụng chênh lệch nhiệt độ và lực đẩy nước ấm để kích hoạt chuyển động uốn chi với hiệu suất 1,84 deg/kJ. Về mặt tối ưu hóa kiến trúc phần cứng, DesignAgent tách biệt suy luận chiến lược của LLM với thao tác vận hành thiết kế cấp thấp, giúp tìm kiếm hình thái robot hiệu quả trên không gian RoboGrammar với điểm thưởng đạt 6.12, vượt trội hơn thuật toán GLSO baseline.

---

## Nguồn (4)
- [[2026-12-18_radar_Geometry_and_collective_bubble|Geometry and collective bubble response govern force generation in bubble-driven acoustic robots]] · [link](https://arxiv.org/abs/2612.25162) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Flat_Tube_Bending_Actuator_for|Flat Tube Bending Actuator for Shape-Changing Wearable Technology]] · [link](https://arxiv.org/abs/2612.25878) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Buoyancy-Assisted_Phase-Change|Buoyancy-Assisted Phase-Change Actuation of a Soft Robotic Limb Using Ambient Thermal Stimuli]] · [link](https://arxiv.org/abs/2612.25893) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_DesignAgent_Efficient_and_Adap|DesignAgent: Efficient and Adaptive Search Framework for Robot Morphology Design]] · [link](https://arxiv.org/abs/2612.25718) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
