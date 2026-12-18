---
aliases:
- dữ liệu lâm sàng
- xạ trị
- hồ sơ bệnh án điện tử
- thiên lệch quan sát
- HealthBench
- nhiễm khuẩn huyết
- SEER
- MIMIC-IV-ED
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-12'
---

# Dữ liệu lâm sàng và AI điều trị — xạ trị, insulin, hồ sơ bệnh án

> 🔬 Nghiên cứu · 12 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Chất lượng dữ liệu và đánh giá: biến đau ngực trong bộ dữ liệu Bệnh tim UCI bị lưu ngược với mô tả ở cả 4 cơ sở [[2026-11-27_radar_Typical_Angina_Reversed_A_Long|nguồn]]; hồ sơ y tế chỉ ghi điều bác sĩ nhận thấy và thiên lệch này lan vào đánh giá AI lâm sàng [[2026-11-24_radar_Observed_Curated_Reused_Observ|nguồn]]; tiêu chí HealthBench phải bản địa hoá cho Nhật Bản [[2026-11-27_radar_JHealthBench-L_Clinician-Revie|nguồn]].
- Điều trị: agent tối ưu liều xạ trị thoả ràng buộc vật lý (RadOncGym) [[2026-11-28_radar_RadOncGym_An_Agent-Based_Frame|nguồn]]; lái mô hình dự đoán liều về mục tiêu lâm sàng (DoseSteer) [[2026-11-27_radar_DoseSteer_Steering_diffusion-b|nguồn]]; giải thích RL định liều insulin cho tiểu đường type 1 [[2026-11-27_radar_XRL4T1D_A_Post-hoc_Explainabil|nguồn]].
- Dữ liệu và văn bản y khoa: sinh hồ sơ bệnh án tổng hợp theo mô tả (InterGenEHR+) [[2026-11-28_radar_InterGenEHR_An_Interactive_Fra|nguồn]]; ghi chú lâm sàng tổng hợp tiếng Bồ Đào Nha [[2026-11-21_radar_LusoClin_A_Synthetic_Clinical_|nguồn]]; liên kết thực thể y sinh toàn tài liệu [[2026-11-21_radar_LongBEL_Long-Context_and_Docum|nguồn]]; [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] giao tiếp bệnh nhân–nhân viên y tế [[2026-11-28_radar_EPPC-CARE_Staged_Hierarchical_|nguồn]]; xử lý biến thiếu trong [[Radar — Bản tin Tổng hợp An ninh Mạng, Doanh thu và Nghiên cứu AI|nghiên cứu Alzheimer]] [[2026-11-21_radar_Statistical_Machine_Learning_a|nguồn]].
- SEER đoán nhiễm khuẩn huyết trong 30 phút đầu tới cấp cứu chỉ từ sinh hiệu và lý do vào viện, nhắm nơi thiếu xét nghiệm: AUROC 0,909 trên tập kiểm tra mù [[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng|MIMIC-IV]], thử thêm trên MC-MED và eICU [[2026-12-03_radar_Predicting_Sepsis_in_Low-Resou|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dữ liệu lâm sàng và AI điều trị — xạ trị, insulin, hồ sơ bệnh án (chi tiết)|Dữ liệu lâm sàng và AI điều trị — xạ trị, insulin, hồ sơ bệnh án — chi tiết]]

## Nguồn (12)
- [[2026-12-03_radar_Predicting_Sepsis_in_Low-Resou|Predicting Sepsis in Low-Resource Environments: A Deployable, Light Mixture of Experts Model]] · [link](https://arxiv.org/abs/2612.02472) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_RadOncGym_An_Agent-Based_Frame|RadOncGym: An Agent-Based Framework for Radiotherapy Dose-Mimicking Optimization]] · [link](https://arxiv.org/abs/2611.33821) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_InterGenEHR_An_Interactive_Fra|InterGenEHR$^+$: An Interactive Framework for Natural Language-Conditioned Generation of Longitudinal Patient Trajectories]] · [link](https://arxiv.org/abs/2611.33788) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_EPPC-CARE_Staged_Hierarchical_|EPPC-CARE: Staged Hierarchical Annotation of Communication Behaviors in Secure Patient-Provider Messages]] · [link](https://arxiv.org/abs/2611.34539) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_XRL4T1D_A_Post-hoc_Explainabil|XRL4T1D: A Post-hoc Explainability Framework for Reinforcement Learning in Type 1 Diabetes Management]] · [link](https://arxiv.org/abs/2611.31498) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Typical_Angina_Reversed_A_Long|Typical Angina, Reversed: A Long-Standing Documentation Error in the UCI Heart Disease Data]] · [link](https://arxiv.org/abs/2611.33248) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_JHealthBench-L_Clinician-Revie|JHealthBench-L: Clinician-Reviewed Localization of HealthBench for Rubric-Based Medical LLM Evaluation in Japan]] · [link](https://arxiv.org/abs/2611.34024) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DoseSteer_Steering_diffusion-b|DoseSteer: Steering diffusion-based dose prediction models towards clinical targets via Dual-Response Guidance]] · [link](https://arxiv.org/abs/2611.33577) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Observed_Curated_Reused_Observ|Observed, Curated, Reused: Observation Bias in Clinical AI Evaluation]] · [link](https://arxiv.org/abs/2611.27301) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Statistical_Machine_Learning_a|Statistical, Machine Learning and Deep Learning Methods for Missing Covariates: An Empirical Evaluation with Applications to Alzheimer's Disease Research]] · [link](https://arxiv.org/abs/2611.25219) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LusoClin_A_Synthetic_Clinical_|LusoClin: A Synthetic Clinical Note Dataset for Medical Information Retrieval in European Portuguese]] · [link](https://arxiv.org/abs/2611.23454) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LongBEL_Long-Context_and_Docum|LongBEL: Long-Context and Document-Consistent Biomedical Entity Linking]] · [link](https://arxiv.org/abs/2605.13451) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế của AI Agent khi chỉnh sửa mô hình thế giới y tế]]
- [[Radar — Ứng dụng AI trong Chẩn đoán Y tế, Dinh dưỡng và Hỗ trợ Pháp lý]]