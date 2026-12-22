---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["GBVI", "POMDPs", "Belief Approximation", "Hamiltonian Flow", "Variational Inference", "Reinforcement Learning"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Phương pháp GBVI xấp xỉ niềm tin cho bài toán POMDPs quan sát thưa

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- GBVI (Generative Belief Variational Inference) giải quyết bài toán tích tụ sai số bộ nhớ trong POMDPs khi môi trường thiếu quan sát thông tin liên tục qua nhiều bước thời gian.
- Phân rã sự thay đổi niềm tin thành 2 thao tác: Dịch chuyển (Transport - di chuyển khối xác suất) và Tái trọng số (Reweighting - điều chỉnh xác suất tại chỗ).
- Sử dụng dòng Hamiltonian phụ thuộc bộ nhớ để dịch chuyển xác suất qua các mốc thời gian và bộ nhớ lặp có cổng để tái trọng số.
- Cả hai thao tác đều được học hoàn toàn từ dữ liệu quan sát mà không cần truy cập trạng thái thực (ground-truth states).
- Đánh bại các mô hình baseline lặp, biến phân và hạt (particle-based) trên các môi trường Symmetric Light-Dark, Atari che khuất và Area Search.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp GBVI xấp xỉ niềm tin cho bài toán POMDPs quan sát thưa (chi tiết)|Phương pháp GBVI xấp xỉ niềm tin cho bài toán POMDPs quan sát thưa — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Semi-Implicit_Belief_Approxima|Semi-Implicit Belief Approximation with Learned Transport and Reweighting for POMDPs]] · [link](https://arxiv.org/abs/2612.29701) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
