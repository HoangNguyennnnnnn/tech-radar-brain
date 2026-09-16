---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-17
---

# Ứng dụng AI trong Nông nghiệp và Nhận diện sinh học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Nông nghiệp và Nhận diện sinh học]] · 2 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **Phát hiện nụ hoa bông với Cotton-SF YOLO**: Việc phát hiện sớm nụ hoa bông đóng vai trò quan trọng trong giám sát sinh trưởng nông nghiệp nhưng gặp khó khăn do kích thước nhỏ, dễ bị che khuất và độ tương phản thấp so với lá. Khung Cotton-SF YOLO (phát triển từ YOLO26m) tích hợp mạng tích chập Dynamic Snake Convolution để trích xuất biên dạng biến dạng và mô-đun điều chế đặc trưng miền tần số để lọc nhiễu nền lá bông. Mô hình đạt chỉ số mAP50 là 0.8196, cải thiện đáng kể so với bản gốc.
- **Nhận diện thực vật tại PlantCLEF 2026**: Đội ngũ DS@GT ARC giới thiệu giải pháp đạt giải ba cho bài toán dự đoán mọi loài thực vật có mặt trong ảnh chụp thảm thực vật độ phân giải cao (3000 x 3000 pixel) dù chỉ được huấn luyện trên ảnh đơn nhãn của từng cây riêng lẻ. Hệ thống xây dựng quanh mô hình phân loại DINOv2 ViT-L/14 tinh chỉnh áp dụng trên phân rã ô đa quy mô (multi-scale tile decomposition), kết hợp bộ truy xuất kNN của FAISS, lọc theo vùng địa lý Tây Nam Âu và demotion theo độ cao/vị trí địa lý (habitat-fit demotion).

## Nguồn (2)
- [[2026-07-17_radar_Cotton-SF_YOLO_Learning_Struct|Cotton-SF YOLO: Learning Structural and Frequency Cues for Early Cotton Square Detection in Complex Field Environments]] · [link](https://arxiv.org/abs/2607.14445) · 📅 Fri, 17 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_Multi-Scale_ViT_Inference_with|Multi-Scale ViT Inference with Habitat-Fit Priors and kNN Retrieval for Multi-Species Plant Identification]] · [link](https://arxiv.org/abs/2607.14509) · 📅 Fri, 17 Jul 2026 00:00:00 -0400