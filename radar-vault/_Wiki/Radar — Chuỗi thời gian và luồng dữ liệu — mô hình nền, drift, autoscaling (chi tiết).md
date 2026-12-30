---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling]] · 12 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

9 bài arXiv về dự báo [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] và học trên [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]].

- Benchmark có nguyên tắc cho bộ phát hiện [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|concept drift]] trong học [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] — thay giao thức lỏng, ngữ nghĩa cảnh báo mơ hồ. [[2026-11-27_radar_Yet_Another_Concept_Drift_Benc|nguồn]]
- Thích ứng thưa cho in-context learning trên [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|IoT]] với [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] dạng bảng. [[2026-11-27_radar_Sparse_Adaptation_for_In-Conte|nguồn]]
- Kiểm định tuần tự và phát hiện điểm thay đổi trên [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|luồng dữ liệu]] phức tạp nhiều chiều (vd [[Radar — Khảo sát thực nghiệm về thực hành metadata của các thư viện trên PyPI|metadata]] lưu lượng mạng) dựa trên lỗi của mô hình không giám sát. [[2026-11-27_radar_Sequential_Testing_on_Complex_|nguồn]]
- [[Radar — Bất cập Bảo mật và Sai lệch Ngôn ngữ-Chữ viết trên các Mô hình AI|Pretraining]] cho dự báo trên CSDL quan hệ (log giao dịch [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng|bất đồng bộ]]) thay vì huấn luyện riêng mô hình cho từng mục tiêu dự báo. [[2026-11-27_radar_Pretraining_for_Forecasting_in|nguồn]]
- Hệ dự báo chuỗi thời gian trực tuyến cho [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|autoscaling]] chủ động trong hệ phân tán lớn — ưu tiên dự báo ngắn hạn chính xác, độ trễ thấp. [[2026-11-27_radar_Online_Prediction_System_for_P|nguồn]]
- FERRETS: biến đổi ký hiệu không cần nhãn, mở rộng được cho phân loại chuỗi thời gian (dựa trên WEASEL 2). [[2026-11-27_radar_FERRETS_A_Scalable_Symbolic_Tr|nguồn]]
- CovNovBench: benchmark [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] chuỗi thời gian có biến đồng hành khi giá trị biến đồng hành mới lạ (dự báo theo can thiệp). [[2026-11-27_radar_CovNovBench_A_Benchmark_for_Ev|nguồn]]
- Thích ứng tăng dần theo miền có hồi quy cho [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] chuỗi thời gian khi điều kiện vận hành thay đổi, không [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] điều kiện cũ. [[2026-11-21_radar_Recurrent_Domain_Incremental_A|nguồn]]
- FlexTSF: mô hình dự báo chuỗi thời gian linh hoạt cho dữ liệu lấy mẫu không đều, không phụ thuộc nội suy. [[2026-11-21_radar_FlexTSF_A_Flexible_Forecasting|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về dự báo và điền chuỗi thời gian.

- Kiểm tra lại 14 vòng phát triển hệ [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|cảnh báo sớm]] chuỗi thời gian: chia train-test theo thời gian chưa đủ, pipeline nhiều bảng vẫn rò thông tin tương lai và sinh [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|báo động ảo]] [[2026-12-03_radar_Automated_Machine_Learning_for|nguồn]]
- SCOPE: mô hình khuếch tán có điều kiện dựa trên 'giàn giáo biên' để điền [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|dữ liệu giao thông]] khi cảm biến mất tín hiệu liên tục [[2026-12-03_radar_SCOPE_Decoupling_Condition_Sca|nguồn]]
- Học chuyển giao từ dữ liệu tập thể dục để dự báo [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|nhịp tim]] khi hành quân mang tải bằng thiết bị đeo, vì dữ liệu hành quân khó thu [[2026-12-03_radar_Cross-Activity_Transfer_Learni|nguồn]]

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