---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-01
status: draft
source_count: 3
---

# Mô phỏng Vật lý và Dựng Hình 3D Chuyên sâu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô phỏng Vật lý và Dựng Hình 3D Chuyên sâu]] · 3 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Nghiên cứu ứng dụng AI vào mô phỏng vật lý và đồ họa 3D đang chuyển từ việc tạo ra hình ảnh cảm quan sang tạo ra dữ liệu kỹ thuật chuẩn xác. VisionCoder cho phép MLLM tái cấu trúc vật thể 3D từ video thành mã nguồn mô phỏng. Khi thực thi mã này trong máy nghe vật lý (physics engine), mô hình tự xác minh các quy luật động lực học mà không cần dữ liệu gắn nhãn của con người hay quỹ đạo robot.

Để kiểm tra năng lực kỹ thuật thực tế, bộ benchmark BlenderWorks xây dựng 67 tác vụ thiết kế 3D từ các bản vẽ đo đạc và bằng sáng chế. Hệ thống sử dụng quy trình Bind-then-Probe để kiểm tra tính toàn vẹn hình học và động lực học. Kết quả cho thấy mô hình cao nhất là GPT-6.2 Sol chỉ hoàn thành trọn vẹn 49.3% số tác vụ. Trong mảng mô phỏng biến dạng động lực học, CrashBoxNet (sử dụng Transolver physics-attention) cùng bộ dữ liệu CrashBoxSim hỗ trợ dự đoán chính xác ứng suất và biến dạng nhựa của cấu trúc kim loại bị va chạm với thời gian huấn luyện dưới 2 giờ trên GPU phổ thông.

---

## Nguồn (3)
- [[2027-01-01_radar_CrashBoxNet_and_CrashBoxSim_A_|CrashBoxNet and CrashBoxSim: A Neural Full-Field Surrogate and an Open Dataset for Progressive Crushing]] · [link](https://arxiv.org/abs/2612.47239) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_VisionCoder_Reinforcing_Physic|VisionCoder: Reinforcing Physical Understanding by Reconstructing the World as Executable Code]] · [link](https://arxiv.org/abs/2612.48731) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_BlenderWorks_Can_Multimodal_Ag|BlenderWorks: Can Multimodal Agents Do Real Work in Blender?]] · [link](https://arxiv.org/abs/2612.43824) · 📅 2026-12-31T00:00:00.000Z
