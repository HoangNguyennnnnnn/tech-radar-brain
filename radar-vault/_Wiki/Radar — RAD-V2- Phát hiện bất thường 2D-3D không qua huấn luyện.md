---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["RAD-V2", "Anomaly Detection", "Zero-Shot", "Any-Shot", "Multimodal Inspection", "Industrial QA"]
updated: 2026-12-27
status: draft
source_count: 1
---

# RAD-V2: Phát hiện bất thường 2D/3D không qua huấn luyện

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt RAD-V2, khung kiểm tra khuyết tật không cần huấn luyện (training-free) hỗ trợ cả ảnh 2D và dữ liệu 3D.
- Lưu trữ bộ nhớ đặc trưng mẫu chuẩn xuyên sản phẩm, cho phép thêm mẫu tham chiếu mới mà không cần cập nhật trọng số mạng.
- Sử dụng thuật toán truy xuất theo ngữ cảnh và tính điểm sai lệch trên từng vùng nhỏ (nearest-patch scoring).
- Tăng đến 10.9% điểm AP điểm ảnh so với Dinomaly trên bài kiểm tra 2D đa lớp và tăng 14.9% khi có 1 mẫu tham chiếu.
- Vượt trội các mô hình kiểm định chuyên dụng trên bộ dữ liệu Eyecandies (+10.9% AUROC) và Anomaly-ShapeNet (+10.2% AUROC).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — RAD-V2- Phát hiện bất thường 2D-3D không qua huấn luyện (chi tiết)|RAD-V2: Phát hiện bất thường 2D/3D không qua huấn luyện — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_RAD-V2_Is_Task-Specific_Traini|RAD-V2: Is Task-Specific Training Necessary for Any-Shot Multimodal 2D/3D Anomaly Detection?]] · [link](https://arxiv.org/abs/2612.31859) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
