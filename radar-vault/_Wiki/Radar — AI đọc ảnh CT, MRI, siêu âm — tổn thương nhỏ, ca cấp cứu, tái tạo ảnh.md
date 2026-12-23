---
type: note
aliases:
- chẩn đoán hình ảnh
- chụp CT
- MRI
- siêu âm
- VLM y khoa
- MRI não
- MR fingerprinting
- X-quang ngực
- VoxLQ
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-23'
---

# AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Tổn thương nhỏ dễ bị bỏ sót: ở 384 px, di căn não 0,1 mL chiếm chưa tới 1/4 token thị giác [[2026-11-28_radar_Can_Its_Own_Misses_Teach_an_ML|nguồn]]; mô hình đạt Dice cao vẫn bỏ sót nhiều tổn thương nhỏ trên MRI não [[2026-11-21_radar_Component-Adaptive_and_Lesion-|nguồn]]; tiên nghiệm sinh khi tái tạo ảnh có thể 'chữa lành' chính tổn thương cần tìm [[2026-11-27_radar_Do_Not_Let_the_Prior_Heal_the_|nguồn]].
- VLM đọc ca thật: 6 VLM đọc 100 ca CT/[[Radar — Nghiên cứu AI trong Y tế và Khoa học|MRI]] cấp cứu — đo độ chính xác và cách điều hướng ảnh [[2026-11-21_radar_Diagnostic_Accuracy_and_Naviga|nguồn]]; khám tương tác bệnh tim bẩm sinh (CHD-Bench) [[2026-11-28_radar_CHD-Bench_Diagnosing_Congenita|nguồn]]; nhận diện ảnh chụp mạch vành (CAG-VLM) [[2026-11-21_radar_CAG-VLM_Fine-Tuning_of_a_Large|nguồn]].
- Tái tạo và đo đạc: CT 4D theo pha thở [[2026-11-27_radar_BreathSplat_Grounding_One_Smoo|nguồn]]; hiệu chuẩn kênh siêu âm [[2026-11-27_radar_CROSS-Calib_Selective_Channel_|nguồn]]; số đo siêu âm cơ lệch vì hình học khung và overfit bảng xếp hạng [[2026-11-27_radar_Frame_geometry_fascicle_extrap|nguồn]].
- [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình nền]] phân đoạn chuyển từ CT/[[Radar — Nghiên cứu AI trong Y tế và Khoa học|MRI]] sang PET [[2026-11-21_radar_How_Well_Do_Segmentation_Found|nguồn]]; mô phỏng khớp thái dương hàm [[2026-11-21_radar_Simulation_of_temporomandibula|nguồn]].
- MRI não: mô hình thế giới dựa trên vật lý cho vi cấu trúc mô não [[2026-12-03_radar_A_Physics-Grounded_World_Model|nguồn]]; nội suy lần chụp bị thiếu khi theo dõi Alzheimer (VoxLQ) [[2026-12-03_radar_VoxLQ_Longitudinal_Brain_MRI_I|nguồn]].
- Tăng tốc ước lượng độ bất định trong MR fingerprinting cho ung thư, [[Radar — Dữ liệu lâm sàng và AI điều trị — xạ trị, insulin, hồ sơ bệnh án|xạ trị]] [[2026-12-03_radar_Accelerating_Complex-valued_Un|nguồn]]; phân loại X-quang ngực bình thường/nghi ngờ trên CheXpert [[2026-12-03_radar_Chest_X-ray_Triage_with_Attent|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh (chi tiết)|AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh — chi tiết]]

## Nguồn (15)
- [[2026-12-03_radar_A_Physics-Grounded_World_Model|A Physics-Grounded World Model of Brain Tissue: Rendering, Inverting and Intervening on Microstructure in MRI]] · [link](https://arxiv.org/abs/2612.02861) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Accelerating_Complex-valued_Un|Accelerating Complex-valued Uncertainty Estimation via Sparsity Exploration and Exploitation]] · [link](https://arxiv.org/abs/2612.02622) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Chest_X-ray_Triage_with_Attent|Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts]] · [link](https://arxiv.org/abs/2612.02748) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_VoxLQ_Longitudinal_Brain_MRI_I|VoxLQ: Longitudinal Brain MRI Interpolation with Actual Follow-Up Intervals and Native 3D Quadratic Deformation]] · [link](https://arxiv.org/abs/2612.02957) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Can_Its_Own_Misses_Teach_an_ML|Can Its Own Misses Teach an MLLM to Find Small Brain Metastases?]] · [link](https://arxiv.org/abs/2611.33836) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_CHD-Bench_Diagnosing_Congenita|CHD-Bench: Diagnosing Congenital Heart Disease through Interactive Examination]] · [link](https://arxiv.org/abs/2611.33775) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Frame_geometry_fascicle_extrap|Frame geometry, fascicle extrapolation and leaderboard overfitting in muscle ultrasound]] · [link](https://arxiv.org/abs/2611.33539) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Do_Not_Let_the_Prior_Heal_the_|Do Not Let the Prior Heal the Anomaly: Selective Anchoring for Detection from Incomplete Measurements]] · [link](https://arxiv.org/abs/2611.33331) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CROSS-Calib_Selective_Channel_|CROSS-Calib: Selective Channel Calibration for Ultrasound Reconstruction]] · [link](https://arxiv.org/abs/2611.31684) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_BreathSplat_Grounding_One_Smoo|BreathSplat: Grounding One Smooth Motion in the Breathing Phase for 4D Cone-Beam CT]] · [link](https://arxiv.org/abs/2611.33392) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Simulation_of_temporomandibula|Simulation of temporomandibular joint space changes based on rigid-body transformation using virtual and semi-virtual models: a proof-of-concept study]] · [link](https://arxiv.org/abs/2604.25322) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_How_Well_Do_Segmentation_Found|How Well Do Segmentation Foundation Models Generalize Across Structural and Functional Medical Imaging?]] · [link](https://arxiv.org/abs/2602.07643) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Diagnostic_Accuracy_and_Naviga|Diagnostic Accuracy and Navigation Behavior of Vision-Language Model Agents Reading Emergency CT and MRI Examinations]] · [link](https://arxiv.org/abs/2611.23480) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Component-Adaptive_and_Lesion-|Component-Adaptive and Lesion-Level Supervision for Improved Small Structure Segmentation in Brain MRI]] · [link](https://arxiv.org/abs/2604.08015) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_CAG-VLM_Fine-Tuning_of_a_Large|CAG-VLM: Fine-Tuning of a Large-Scale Model to Recognize Angiographic Images for Next-Generation Diagnostic Systems]] · [link](https://arxiv.org/abs/2505.04964) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — 6. Ứng dụng AI trong Khoa học & Y tế]]
- [[Radar — Nghiên cứu AI trong Y tế và Khoa học]]
- [[Radar — AI trong Chẩn đoán Hình ảnh Y tế và Phẫu thuật]]