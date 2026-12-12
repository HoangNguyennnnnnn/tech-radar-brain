---
type: note
aliases:
- chuỗi thời gian
- mô hình nền
- concept drift
- luồng dữ liệu
- autoscaling
- cảnh báo sớm
- báo động ảo
- dữ liệu giao thông
- nhịp tim
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-12'
---

# Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling

> 🔬 Nghiên cứu · 12 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mô hình nền chuỗi thời gian: benchmark khi biến đồng hành mới lạ (CovNovBench) [[2026-11-27_radar_CovNovBench_A_Benchmark_for_Ev|nguồn]]; thích ứng tăng dần khi điều kiện vận hành đổi [[2026-11-21_radar_Recurrent_Domain_Incremental_A|nguồn]]; dữ liệu lấy mẫu không đều (FlexTSF) [[2026-11-21_radar_FlexTSF_A_Flexible_Forecasting|nguồn]]; pretraining dự báo trên CSDL quan hệ [[2026-11-27_radar_Pretraining_for_Forecasting_in|nguồn]].
- Luồng dữ liệu: benchmark có nguyên tắc cho phát hiện concept drift [[2026-11-27_radar_Yet_Another_Concept_Drift_Benc|nguồn]]; kiểm định tuần tự trên luồng nhiều chiều [[2026-11-27_radar_Sequential_Testing_on_Complex_|nguồn]]; in-context learning thưa trên luồng [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|IoT]] [[2026-11-27_radar_Sparse_Adaptation_for_In-Conte|nguồn]].
- Hệ thống: dự báo trực tuyến cho autoscaling chủ động [[2026-11-27_radar_Online_Prediction_System_for_P|nguồn]]; phân loại [[Radar — Mô Hình Dự Báo Bán Hàng Chronos-3 Của Amazon|chuỗi thời gian]] mở rộng được (FERRETS) [[2026-11-27_radar_FERRETS_A_Scalable_Symbolic_Tr|nguồn]].
- Hệ cảnh báo sớm: chia train-test theo thời gian chưa đủ, pipeline nhiều bảng vẫn rò thông tin tương lai và sinh báo động ảo [[2026-12-03_radar_Automated_Machine_Learning_for|nguồn]].
- Điền dữ liệu giao thông khi cảm biến mất tín hiệu (SCOPE) [[2026-12-03_radar_SCOPE_Decoupling_Condition_Sca|nguồn]]; dự báo nhịp tim khi hành quân mang tải bằng thiết bị đeo [[2026-12-03_radar_Cross-Activity_Transfer_Learni|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling (chi tiết)|Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling — chi tiết]]

## Nguồn (12)
- [[2026-12-03_radar_Automated_Machine_Learning_for|Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms]] · [link](https://arxiv.org/abs/2612.02739) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_SCOPE_Decoupling_Condition_Sca|SCOPE: Decoupling Condition Scaffolds from Diffusion Targets for Probabilistic Traffic Imputation]] · [link](https://arxiv.org/abs/2612.02463) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Cross-Activity_Transfer_Learni|Cross-Activity Transfer Learning for Wearable Heart Rate Forecasting During Loaded Marching]] · [link](https://arxiv.org/abs/2612.02827) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Yet_Another_Concept_Drift_Benc|Yet Another Concept Drift Benchmark? A Principled Framework for Evaluating Drift Detectors]] · [link](https://arxiv.org/abs/2611.33424) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Sparse_Adaptation_for_In-Conte|Sparse Adaptation for In-Context Learning on Data Streams]] · [link](https://arxiv.org/abs/2611.33325) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Sequential_Testing_on_Complex_|Sequential Testing on Complex and High Dimensional Data Streams Leveraging Unsupervised Model Errors]] · [link](https://arxiv.org/abs/2611.33238) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Pretraining_for_Forecasting_in|Pretraining for Forecasting in Relational Databases]] · [link](https://arxiv.org/abs/2611.33645) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Online_Prediction_System_for_P|Online Prediction System for Proactive Autoscaling]] · [link](https://arxiv.org/abs/2611.33332) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FERRETS_A_Scalable_Symbolic_Tr|FERRETS: A Scalable Symbolic Transform for Time Series Classification]] · [link](https://arxiv.org/abs/2611.33249) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CovNovBench_A_Benchmark_for_Ev|CovNovBench: A Benchmark for Evaluating Time Series Foundation Models under Covariate Novelty]] · [link](https://arxiv.org/abs/2611.33732) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Recurrent_Domain_Incremental_A|Recurrent Domain Incremental Adaptation of Time-Series Foundation Models]] · [link](https://arxiv.org/abs/2611.24075) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_FlexTSF_A_Flexible_Forecasting|FlexTSF: A Flexible Forecasting Model for Time Series with Variable Regularities]] · [link](https://arxiv.org/abs/2410.23160) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian]]
- [[Radar — Chuỗi Thời gian & Phát hiện Bất thường]]