---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- CMoE
- Mixture-of-Experts
- Quantum-Inspired
- Continuous Control
- Spectral Routing
- Soft Actor-Critic
updated: '2026-12-30'
status: draft
source_count: 1
---

# Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control)

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- CMoE (Contrastive Mixture-of-Experts) ứng dụng nguyên lý cơ học lượng tử để giải quyết hiện tượng suy sụp chuyên gia (expert collapse) trong bài toán điều khiển liên tục.
- Sử dụng cơ chế định tuyến phổ (spectral routing) dựa trên các giá trị riêng (eigenvalues) của ma trận mật độ cổng có thể học được.
- Phân chia các chuyên gia thành 2 nhóm thành phần chức năng: Tích cực (positive) và Tiêu cực (negative).
- Hàm mục tiêu 3 thành phần: tổn thất dự báo tác vụ, ràng buộc trực giao giữa chuyên gia tích cực/tiêu cực, và độ hỗn loạn phổ đối chứng (contrastive spectral entropy).
- Tích hợp vào thuật toán Soft Actor-Critic (SAC) thử nghiệm trên môi trường Gymnasium MuJoCo cho kết quả mở rộng tham số ổn định và chống chọi tốt với môi trường biến đổi (non-stationarity).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control) (chi tiết)|Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Quantum-Inspired_Contrastive_M|Quantum-Inspired Contrastive Mixture-of-Experts for Continuous Control]] · [link](https://arxiv.org/abs/2612.29460) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung kiến trúc MoEAD cho xe tự lái end-to-end dựa trên mô hình khuếch tán]]