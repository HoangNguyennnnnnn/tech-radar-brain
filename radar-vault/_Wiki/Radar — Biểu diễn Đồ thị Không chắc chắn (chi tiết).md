---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-04
status: draft
source_count: 1
---

# Biểu diễn Đồ thị Không chắc chắn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Biểu diễn Đồ thị Không chắc chắn]] · 1 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Đánh giá truy xuất cấu trúc trên đồ thị có xác suất tồn tại cạnh là bài toán kinh điển thuộc nhóm #P-hard dưới góc nhìn PWS. Thuật toán Expected-WL (E-WL) mở rộng bài kiểm tra Weisfeiler-Lehman bằng cách tính trung bình và phương sai dạng đóng của số lượng nhãn lân cận trong thời gian tuyến tính. Phương pháp chứng minh kênh phương sai làm mịn vượt trội so với chỉ dùng trung bình, và các phương pháp nhúng thuần hình học bị "mù" trước độ không chắc chắn của cạnh. Kỹ thuật Count-sketch sau đó nén các token E-WL thành một vectơ độ dài cố định, đạt chỉ số ARI từ 0,97 đến 1,00 trong bài toán gom cụm phụ thuộc độ không chắc chắn, hỗ trợ quy mô đồ thị lên tới 59 triệu nút.

---

## Nguồn (1)
- [[2026-12-04_radar_E-WL_Sampling-Free_Uncertain_G|E-WL: Sampling-Free Uncertain Graph Embeddings]] · [link](https://arxiv.org/abs/2612.03503) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
