---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-21
---

# Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real]] · 4 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Chuyển giao từ mô phỏng ra thực tế (Sim2Real) luôn vướng phải rào cản độ lệch động lực học phần cứng (mô-men xoắn, độ rơ truyền động, độ trễ hệ thống, biến dạng vật thể):
- **Bù biến dạng lò xo ([[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real|DAS-Sim2Real]]):** Tách biệt hệ điều khiển không gian chấp hành bậc hai có độ trễ với tính toán lực lò xo Hooke. Robot 1 chân chạy chính sách Sim2Real duy trì nhảy liên tục 5 giây trên phần cứng thực tế, trong khi mô hình bỏ qua động lực học này hoàn toàn thất bại.
- **Ước lượng lực không cảm biến:** Mô hình ẩn ánh xạ từ trạng thái và mô-men xoắn lý thuyết sang lệnh PWM/dòng điện nguyên bản. Giúp tay robot SO-101 và Amazing Hand đạt sai số bám quỹ đạo chỉ 1mm mà không cần lắp thêm cảm biến lực đắt tiền.
- **Bộ đệm độ trễ lệnh (Sys0.5):** Hoạt động ở tần số cao giữa System 1 (VLA sinh hành động chậm) và System 0 (điều khiển mô-tơ),Sys0.5 điều chỉnh hành động dựa trên phản hồi proprioceptive thời gian thực, nâng tỷ lệ thành công khi bị trễ lệnh 1000ms từ 2.6% lên 36.3%.
- **Động lực học vật thể mềm:** Mô hình hóa vật liệu mềm dưới dạng hàm Lagrangian liên tục điểm độc lập với không gian, giúp robot dự đoán và lập kế hoạch di chuyển cho các vật thể biến dạng mà không cần huấn luyện lại.

---

## Nguồn (4)
- [[2026-12-19_radar_DAS-Sim2Real_A_Decoupled_Actua|DAS-Sim2Real: A Decoupled Actuator--Spring Sim2Real Framework for Reinforcement Learning with High-Reduction-Ratio, Low-Stiffness Series Elastic Actuators]] · [link](https://arxiv.org/abs/2612.28140) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Computed_Torque_Controls_Any_C|Computed Torque Controls Any Chain Through Implicit Force-Sensorless Actuation Models]] · [link](https://arxiv.org/abs/2612.23672) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Sys05_Decoupling_Action_Genera|Sys0.5: Decoupling Action Generation from Physical Execution for Dexterous Manipulation]] · [link](https://arxiv.org/abs/2612.19876) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Learning_Lagrangians_as_Transf|Learning Lagrangians as Transferable Material Primitives for Manipulating Flexible Objects]] · [link](https://arxiv.org/abs/2612.19535) · 📅 Tue, 15 Dec 2026 00:00:00 -0500