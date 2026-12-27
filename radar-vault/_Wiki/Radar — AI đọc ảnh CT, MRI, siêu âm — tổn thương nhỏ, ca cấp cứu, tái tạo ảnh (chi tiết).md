---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh]] · 15 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

11 bài arXiv về AI trong [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|chẩn đoán hình ảnh]].

- MLLM có học được từ chính lần bỏ sót để tìm di căn não nhỏ không — ở 384 px, tổn thương 0,1 mL chiếm chưa tới một phần tư token thị giác. [[2026-11-28_radar_Can_Its_Own_Misses_Teach_an_ML|nguồn]]
- CHD-Bench: chẩn đoán bệnh tim bẩm sinh qua khám tương tác như bác sĩ (cuộn lát CT/[[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]], xoay ảnh [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|tái dựng 3D]]). [[2026-11-28_radar_CHD-Bench_Diagnosing_Congenita|nguồn]]
- [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|Siêu âm]] cơ: hình học khung lưu, cách ngoại suy bó cơ ra ngoài ảnh và việc overfit bảng xếp hạng công khai làm sai lệch số đo tự động. [[2026-11-27_radar_Frame_geometry_fascicle_extrap|nguồn]]
- 'Đừng để tiên nghiệm chữa lành bất thường': tiên nghiệm sinh khôi phục ảnh [[Radar — Rủi ro LLM Y tế từ bỏ tư vấn an toàn trước áp lực của bệnh nhân|y khoa]] từ đo đạc thiếu có thể xoá chính tổn thương cần phát hiện — đề xuất neo chọn lọc phần đo tin cậy. [[2026-11-27_radar_Do_Not_Let_the_Prior_Heal_the_|nguồn]]
- CROSS-Calib: hiệu chuẩn kênh có chọn lọc cho tái tạo ảnh siêu âm, loại nhiễu thoáng qua mà vẫn giữ tiếng vọng hợp lệ. [[2026-11-27_radar_CROSS-Calib_Selective_Channel_|nguồn]]
- BreathSplat: neo một chuyển động mượt vào pha thở cho [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|chụp CT]] chùm nón 4D, khi mỗi pha chỉ được chụp từ vài góc. [[2026-11-27_radar_BreathSplat_Grounding_One_Smoo|nguồn]]
- Mô phỏng thay đổi khe khớp thái dương hàm bằng biến đổi vật rắn trên mô hình ảo và bán ảo, tích hợp dữ liệu đa phương thức — nghiên cứu chứng minh khái niệm. [[2026-11-21_radar_Simulation_of_temporomandibula|nguồn]]
- [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|Mô hình nền]] phân đoạn khái quát tới đâu giữa ảnh y khoa cấu trúc (CT, [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]]) và ảnh chức năng (PET). [[2026-11-21_radar_How_Well_Do_Segmentation_Found|nguồn]]
- Độ chính xác chẩn đoán và hành vi điều hướng ảnh của agent VLM khi đọc 100 ca CT/[[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]] cấp cứu (6 VLM, nghiên cứu hồi cứu). [[2026-11-21_radar_Diagnostic_Accuracy_and_Naviga|nguồn]]
- Giám sát theo thành phần và theo từng tổn thương để phân đoạn cấu trúc nhỏ trong [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI não]] — mô hình đạt Dice cao vẫn có thể bỏ sót nhiều tổn thương nhỏ. [[2026-11-21_radar_Component-Adaptive_and_Lesion-|nguồn]]
- CAG-VLM: [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] mô hình lớn để nhận diện ảnh chụp mạch vành, hướng tới hệ hỗ trợ chẩn đoán bệnh động mạch vành thế hệ mới. [[2026-11-21_radar_CAG-VLM_Fine-Tuning_of_a_Large|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về AI cho ảnh [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]] và X-quang.

- Mô hình thế giới dựa trên vật lý cho mô não: dựng ảnh, suy ngược và can thiệp vào vi cấu trúc trong ảnh MRI [[2026-12-03_radar_A_Physics-Grounded_World_Model|nguồn]]
- Tăng tốc ước lượng độ bất định cho mạng nơ-ron số phức trong chụp MR fingerprinting (dùng cho ung thư, xạ trị) bằng cách khai thác tính thưa [[2026-12-03_radar_Accelerating_Complex-valued_Un|nguồn]]
- Phân loại X-quang ngực bình thường/nghi ngờ trên CheXpert bằng DenseNet-121 có attention, tách phần cải thiện xếp hạng khỏi phần do đổi ngưỡng vận hành [[2026-12-03_radar_Chest_X-ray_Triage_with_Attent|nguồn]]
- [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|VoxLQ]]: nội suy ảnh [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI não]] theo dõi dọc ([[Radar — Nghiên cứu AI trong Y tế và Khoa học|Alzheimer]]) theo đúng khoảng cách tái khám thực tế và biến dạng 3D bậc hai, để bù các lần chụp bị thiếu [[2026-12-03_radar_VoxLQ_Longitudinal_Brain_MRI_I|nguồn]]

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