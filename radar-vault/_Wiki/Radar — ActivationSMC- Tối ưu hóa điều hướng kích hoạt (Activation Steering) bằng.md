---
aliases:
- ActivationSMC
- Sequential Monte Carlo
- Activation Steering
- Black-Box Optimization
- Stable Diffusion
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-29
---

# ActivationSMC: Tối ưu hóa điều hướng kích hoạt (Activation Steering) bằng

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- ActivationSMC là khung làm việc hộp đen không cần đạo hàm (derivative-free) dựa trên thuật toán Sequential Monte Carlo để tối ưu hóa điều hướng kích hoạt nội tại của LM.
- Giải quyết bài toán tối ưu hóa hỗn hợp rời rạc - liên tục khi chọn tầng và cường độ can thiệp mà không cần cập nhật trọng số mô hình.
- Nâng cao hiệu năng của các toán tử điều hướng sẵn có như COLD-Steer, AUSteer, CAA và Spherical Steering trên TruthfulQA, R-Bench và AMBER.
- Tăng độ căn chỉnh văn bản - hình ảnh (compositional text-to-image [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá|alignment]]) thêm 20-30% trên [[Radar — Công cụ sáng tạo nội dung đa phương tiện và Mô hình tạo sinh|Stable Diffusion]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — ActivationSMC- Tối ưu hóa điều hướng kích hoạt (Activation Steering) bằng (chi tiết)|ActivationSMC: Tối ưu hóa điều hướng kích hoạt (Activation Steering) bằng — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_ActivationSMC_Sequential_Monte|ActivationSMC: Sequential Monte Carlo for Optimizing Activation Steering]] · [link](https://arxiv.org/abs/2612.29686) · 📅 Mon, 21 Dec 2026 00:00:00 -0500