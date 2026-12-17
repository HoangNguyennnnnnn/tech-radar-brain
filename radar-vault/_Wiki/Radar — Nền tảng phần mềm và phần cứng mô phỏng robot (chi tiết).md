---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-17
status: draft
source_count: 6
---

# Nền tảng phần mềm và phần cứng mô phỏng robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng phần mềm và phần cứng mô phỏng robot]] · 6 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Nhiều công cụ hạ tầng phần mềm và nền tảng mô phỏng mã nguồn mở mới đã được ra mắt nhằm rút ngắn khoảng cách giữa nghiên cứu AI và ứng dụng robot. Đáng chú ý từ ngành công nghiệp, ABB ra mắt OmniCore RobotDriver, xóa bỏ rào cản của ngôn ngữ RAPID độc quyền bằng cách mở giao diện C++, Python và ROS 2 native. Giao tiếp EGMC cho phép các nhà phát triển truyền dòng lệnh điều khiển thời gian thực và ghi lại dữ liệu chuyển động tần số cao để huấn luyện mô hình AI. Phía comma.ai cập nhật openpilot - hệ điều hành tự lái mã nguồn mở hiện tương thích với hơn 325 mẫu xe bán trên thị trường qua thiết bị phần cứng comma four.

Ở phân khúc nhúng và mô phỏng chuyên dụng: Đội ngũ Ash chứng minh mô hình Ash-Droid điều khiển tay máy SO-101 thực hiện tác vụ gắp bút, đưa đồ ăn chạy trực tiếp từ bo mạch Jetson Orin Nano Super (8 GB) mà không cần máy chủ đám mây hay GPU đắt tiền. Hệ thống SurgForge mang đến môi trường mô phỏng song song trên GPU cho các robot phẫu thuật (hỗ trợ dàn máy Sentire C1000 và dVRK), giải quyết đứt gãy dữ liệu phẫu thuật thực tế. Trong khi đó, SlicerCR bổ sung khả năng dựng hình cấu trúc URDF mở rộng và điều khiển robot phẫu thuật dạng vòi/catheter đạt tần số 37–92 Hz trực tiếp trên nền tảng y tế 3D Slicer.

---

## Nguồn (6)
- [[2026-12-17_radar_commaaiopenpilot|commaai/openpilot]] · [link](https://github.com/commaai/openpilot)
- [[2026-12-17_radar_SurgForge_A_Multi-Physics_Simu|SurgForge: A Multi-Physics Simulation and Synthetic Data Platform for Surgical Robot Learning]] · [link](https://arxiv.org/abs/2612.23756) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SlicerCR_Open-Source_Continuum|SlicerCR: Open-Source Continuum Robot Visualization and Control Architecture in 3D Slicer]] · [link](https://arxiv.org/abs/2612.23281) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Physics_Dogma_Fast_and_High-Fi|Physics Dogma: Fast and High-Fidelity Multiphysics Simulation for Robotic Applications]] · [link](https://arxiv.org/abs/2612.23728) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_ABB_wants_AI_developers_to_put|ABB wants AI developers to put its robots to work]] · [link](https://www.therobotreport.com/abb-wants-ai-developers-to-put-its-robots-to-work/) · 📅 Tue, 15 Dec 2026 17:51:13 +0000
- [[2026-12-17_radar_Ash_drives_a_real_robot_arm_fr|Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation]] · [link](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) · 📅 Tue, 15 Dec 2026 15:47:52 GMT
