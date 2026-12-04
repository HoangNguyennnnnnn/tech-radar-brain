---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-04
status: draft
source_count: 4
---

# Mô hình Đa phương thức (MLLM) & Đọc hiểu Hình ảnh Chuyên sâu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Đa phương thức (MLLM) & Đọc hiểu Hình ảnh Chuyên sâu]] · 4 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các mô hình đa phương thức lớn (MLLM) tiếp tục được nâng cao khả năng phân tích chi tiết vùng ảnh và biểu đồ phức tạp. Hệ thống GAR-v2 được huấn luyện trên dữ liệu 2 triệu vùng ảnh filtered để làm chuyên gia phân tích mặt nạ/vùng ảnh, sau đó được chắt lọc (distill) sang GAR-Lite nhằm duy trì năng lực tổng quát của mô hình gốc (Qwen3.5-9B) nhưng cải thiện 12,4–21,7% trên các bài kiểm tra vùng ảnh. Trong lĩnh vực di sản văn hóa, OBS-VM (dựa trên Qwen2-VL-7B) kết hợp hình ảnh thực tế và giải thích tượng hình để tự động nhận diện và diễn giải chữ giáp cốt, nhận được đánh giá cao từ người dùng thử nghiệm. Về khả năng thích ứng, một nghiên cứu đề xuất sử dụng mô hình giáo viên phân tích lỗi sai của mô hình học sinh trên tập validation nhỏ để truy xuất dữ liệu luyện mục tiêu, giúp tối ưu hóa chi phí tinh chỉnh. Nhắm vào bài toán hiểu biểu đồ, ChartAlign thực hiện căn chỉnh không gian giữa biểu đồ chuẩn và biểu đồ minh họa ở cấp độ vision tower/projector, giúp tiết kiệm 11,9 lần thời gian GPU so với tinh chỉnh giám sát QA trên Qwen3.5-9B.

---

## Nguồn (4)
- [[2026-12-04_radar_Grasp_Any_Region_v2_Generalist|Grasp Any Region v2: Generalist Multimodal Region Experts at Scale]] · [link](https://arxiv.org/abs/2612.03255) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Explainable_Oracle_Bone_Script|Explainable Oracle Bone Script Recognition via Multimodal Pictographic Reasoning]] · [link](https://arxiv.org/abs/2612.01735) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Error-driven_Data-efficient_La|Error-driven Data-efficient Large Multimodal Model Tuning]] · [link](https://arxiv.org/abs/2412.15652) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ChartAlign_Decoder-Free_Visual|ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs]] · [link](https://arxiv.org/abs/2612.03124) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
