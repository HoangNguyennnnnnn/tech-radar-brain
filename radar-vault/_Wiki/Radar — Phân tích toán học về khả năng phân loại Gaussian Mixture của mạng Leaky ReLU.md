---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Gaussian Mixture Learning
- Leaky ReLU Networks
- Binary Classification
- Optimization Bounds
- Theoretical AI
updated: '2026-12-15'
status: draft
source_count: 1
---

# Phân tích toán học về khả năng phân loại Gaussian Mixture của mạng Leaky ReLU

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Cung cấp chứng minh toán học chính quy cho khả năng phân loại nhị phân hỗn hợp Gaussian (Gaussian mixture) của mạng nơ-ron Leaky ReLU với độ sâu tùy ý $L \ge 2$.
- Giả định chiều đầu vào $n$, độ rộng lớp ẩn $m$, độ phân tách $a$.
- Huấn luyện toàn bộ các lớp ẩn đồng thời bằng thuật toán SGD theo hàng lô (minibatch SGD) với hàm loss logistic từ khởi tạo ngẫu nhiên.
- Đạt được độ chính xác phân loại $1-\varepsilon$ độc lập với số chiều (dimension-free) và đạt mức tối ưu cận kề về khoảng cách phân tách $a$.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phân tích toán học về khả năng phân loại Gaussian Mixture của mạng Leaky ReLU (chi tiết)|Phân tích toán học về khả năng phân loại Gaussian Mixture của mạng Leaky ReLU — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Learning_Gaussian_mixtures_wit|Learning Gaussian mixtures with deep networks: a near optimal classification accuracy]] · [link](https://arxiv.org/abs/2612.17802) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích]]