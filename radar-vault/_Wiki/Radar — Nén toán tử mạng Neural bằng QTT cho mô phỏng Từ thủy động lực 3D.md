---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- STFNO
- QTT Decomposition
- Magnetohydrodynamics
- Fusion Energy
- Neural Operators
updated: '2026-12-27'
status: draft
source_count: 1
---

# Nén toán tử mạng Neural bằng QTT cho mô phỏng Từ thủy động lực 3D

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ứng dụng phân rã chuỗi tensor định lượng (Quantized Tensor-Train - QTT) để nén các trọng số phổ trong mạng toán tử Fourier (FNO).
- Giới thiệu hai kiến trúc nén: STFNO-QTT (nén trọng số phổ) và ST-NO-QTT (thay thế toán tử phổ bằng hạt nhân không gian thực QTT).
- Áp dụng trên bài toán mô phỏng từ thủy động lực học 3D (E-MHD) trong nghiên cứu năng lượng phản ứng hạt nhân với mã NIMROD.
- Mô hình STFNO-QTT giúp thu nhỏ kích thước mô hình lên tới 85 lần, trong khi ST-NO-QTT thu nhỏ tới 400 lần.
- STFNO-TT đạt độ chính xác cao nhất (lỗi giảm 35% so với mô hình chưa nén) với số lượng tham số ít hơn 41 lần.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nén toán tử mạng Neural bằng QTT cho mô phỏng Từ thủy động lực 3D (chi tiết)|Nén toán tử mạng Neural bằng QTT cho mô phỏng Từ thủy động lực 3D — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Quantized_Tensor-Train_Compres|Quantized Tensor-Train Compressed Neural Operators for 3D Extended-Magnetohydrodynamics Simulation]] · [link](https://arxiv.org/abs/2612.39875) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá khả năng biểu diễn hệ thống vật lý của các kiến trúc mạng Nơ-ron]]