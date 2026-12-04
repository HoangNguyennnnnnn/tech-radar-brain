---
aliases:
- định vị không gian
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-07-14'
---

# Nghiên cứu AI: Thị giác máy tính, Gaussian Splatting và định vị không gian

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-07-13

## Điểm chính

- Evita giới thiệu kiến trúc mạng xương sống (backbone) thống nhất đầu tiên cho việc phân tích kết hợp khung hình RGB và luồng sự kiện [[Radar — Công cụ Cơ sở dữ liệu & Quản lý Hạ tầng|bất đồng bộ]] (RGB-Event parsing).
- Khung AnythingReality hỗ trợ tái tạo [[Gaussian Splatting]] 3D trực tuyến và định vị [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|SLAM]] thời gian thực trong môi trường VR bằng giọng nói.
- StereoSplat+ cho phép tái tạo cảnh 3D Gaussian Splatting chất lượng cao chỉ từ một cặp ảnh stereo duy nhất nhờ sự hỗ trợ của mô hình khuếch tán (diffusion).
- Nghiên cứu về tính cục bộ (locality) trong suy luận thị giác chứng minh các chính sách thị giác tuần hoàn dựa trên nhận thức cục bộ giúp mô hình tổng quát hóa tốt hơn theo chiều dài và độ phức tạp của tác vụ.
- REBASE đề xuất phương pháp loại bỏ không gian con nền tham chiếu để cải thiện độ chính xác của phân vùng ảnh theo ngữ cảnh không cần huấn luyện (In-Context Segmentation).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian (chi tiết)|Nghiên cứu AI: Thị giác máy tính, Gaussian Splatting và định vị không gian — chi tiết]]

## Nguồn (10)
- [[2026-07-13_radar_Weaving_Light_and_Time_Unified|Weaving Light and Time: Unified Harmonic-Geometric Representation Learning for Dense RGB-Event Parsing]] · [link](https://arxiv.org/abs/2607.09143) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_On_Locality_and_Length_General|On Locality and Length Generalization in Visual Reasoning]] · [link](https://arxiv.org/abs/2607.09061) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_REMIND_RE-Identification_with_|REMIND: RE-Identification with Memory for INDoor Navigation]] · [link](https://arxiv.org/abs/2607.09267) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_TSR-Ego_Temporally_Guided_Ster|TSR-Ego: Temporally Guided Stereo Refinement Framework for Egocentric 3D Human Pose Estimation]] · [link](https://arxiv.org/abs/2607.09169) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_SVF-CR_Synchronized_Visual-Fac|SVF-CR: Synchronized Visual-Facial Cross-Refinement for Multimodal Ambivalence and Hesitancy Recognition]] · [link](https://arxiv.org/abs/2607.09417) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_AnythingReality_Robust_Online_|AnythingReality: Robust Online Gaussian Splatting SLAM for Open-Vocabulary VR Scene Exploration]] · [link](https://arxiv.org/abs/2607.09260) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_STEAM_Stable_Self-Training_wit|STEAM: Stable Self-Training with Elastic Matching and Adaptive Purification]] · [link](https://arxiv.org/abs/2607.09057) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Probing_Diffusion_Denoising_Dy|Probing Diffusion Denoising Dynamics for Contrastive Representation Learning]] · [link](https://arxiv.org/abs/2607.09067) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_StereoSplat_Feed-Forward_Stere|StereoSplat+: Feed-Forward Stereo Gaussian Splatting with Diffusion-Assisted Progressive Inference]] · [link](https://arxiv.org/abs/2607.08808) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_REBASE_Reference-Background_Su|REBASE: Reference-Background Subspace Elimination for Training-Free In-Context Segmentation]] · [link](https://arxiv.org/abs/2607.09082) · 📅 Mon, 13 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Ứng dụng AI trong Công nghiệp, Truyền thông và Phân tích Học thuật]]
- [[Radar — AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D-4D]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]