---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SubmodTSO
- Blackbox Optimization
- HBVS
- CARLA ADS
- Automated Grammar Repair
- Spectrum-Based Localization
updated: '2026-12-23'
status: draft
source_count: 3
---

# Phương pháp tối ưu hóa bộ kiểm thử và kiểm định an toàn hệ thống ML

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- SubmodTSO là khung đầu tiên tối ưu hóa bộ kiểm thử hồi quy hộp đen (Test suite optimization) dựa trên tối đa hóa hàm cận mô-đun (submodular function), cung cấp đảm bảo lý thuyết toán học.
- HBVS xây dựng không gian vectơ hành vi từ trạng thái ẩn để đánh giá độ thích đáng bài kiểm thử thời gian thực (runtime test adequacy) cho hệ thống lái xe tự động (ADS).
- Kỹ thuật sửa văn phạm (Grammar repair) tự động 2 pha giúp thu hẹp 73% khoảng cách điểm F1 so với ngữ pháp do nhà phát triển sửa thủ công, nâng cao hiệu quả Fuzzing.
- Trên hệ thống lái xe InterFuser trong CARLA, các cửa sổ vận hành được HBVS đánh giá là "tested-passing" chỉ có tỷ lệ thất bại 0,24% so với mức cơ sở 5,34%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp tối ưu hóa bộ kiểm thử và kiểm định an toàn hệ thống ML (chi tiết)|Phương pháp tối ưu hóa bộ kiểm thử và kiểm định an toàn hệ thống ML — chi tiết]]

## Nguồn (3)
- [[2026-12-23_radar_SubmodTSO_Effective_Blackbox_T|SubmodTSO: Effective Blackbox Test Suite Optimization using Submodular Objectives]] · [link](https://arxiv.org/abs/2612.33797) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Runtime_Test_Adequacy_for_ML-E|Runtime Test Adequacy for ML-Enabled Systems in Test-Based Behavior Vector Spaces]] · [link](https://arxiv.org/abs/2612.34104) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Repairing_Grammars_for_Parsing|Repairing Grammars for Parsing and Producing]] · [link](https://arxiv.org/abs/2612.32514) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa Bayes đa độ chính xác SA-MFBO cho bài toán số chiều cao]]