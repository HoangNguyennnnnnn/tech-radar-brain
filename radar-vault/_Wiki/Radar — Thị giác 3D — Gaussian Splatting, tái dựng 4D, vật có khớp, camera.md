---
aliases:
- tái dựng 3D
- tái dựng 4D
- vật có khớp
- SLAM
- AGPO
- ARC3D
- GRACE
- ExRaGS
- phát hiện bất thường 3D
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-04'
---

# Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera

> 🔬 Nghiên cứu · 17 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- [[Gaussian Splatting]]: cảnh động chuyển động nhanh — phương pháp hiện có tụt 1,1–4,0 dB PSNR ở cảnh múa nhanh (VersionGS) [[2026-11-27_radar_VersionGS_Compact_and_Motion-R|nguồn]]; HDR nhanh gấp 1.000 lần (HDR-GS) [[2026-11-21_radar_HDR-GS_Efficient_High_Dynamic_|nguồn]]; môi trường tán xạ như nước, sương, khói (FoamSurf) [[2026-11-27_radar_FoamSurf_A_Voronoi-Surfel_Repr|nguồn]].
- Tái dựng từ video: trên [[Radar — VLM cho video và suy luận không gian|video dài]], chính sự [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] giới hạn tái dựng 4D feed-forward (Recall4D) [[2026-11-27_radar_Recall4D_Forgetting_Not_Misali|nguồn]]; [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]] hình học trực tuyến thời gian tuyến tính [[2026-11-27_radar_Linear-Time_Online_Visual_Geom|nguồn]]; đồng bộ nhiều video qua quan hệ vật thể 3D [[2026-11-27_radar_Synchronizing_Cameras_via_3D_O|nguồn]].
- Vật có khớp: dựng mesh kín và khớp từ hai trạng thái (ArtTet) [[2026-11-27_radar_ArtTet_Watertight_Part_Meshes_|nguồn]]; dựng cây động học từ video RGB-D (ArtKit) [[2026-11-27_radar_ArtKit_Motion-Driven_Re-Segmen|nguồn]].
- Camera và hình học: mô hình camera radiometric [[2026-11-21_radar_Real_Cameras_are_Radiometric|nguồn]]; tái dựng ở góc nhìn cực đoan (Infer3D) [[2026-11-21_radar_Infer3D_Inverse_Generative_Mod|nguồn]]; stereo có học tiên nghiệm hình dạng không [[2026-11-21_radar_Do_Deep_Stereo_Models_Learn_Sh|nguồn]]; định vị thước đo thật từ một camera cộng IMU (Accord) [[2026-11-21_radar_Accord_Universal_Online_Metric|nguồn]].
- Dựng cảnh: agent LLM dựng cảnh đường phố 3D đầy đủ từ video và [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]] (ARC3D) [[2026-12-03_radar_ARC3D_Agentic_Reconstruction_o|nguồn]]; mô hình dựng một lượt cho nhiều loại camera (GRACE) [[2026-12-03_radar_GRACE_Generalizable_Reconstruc|nguồn]]; mô phỏng radar bằng [[Gaussian Splatting]] (ExRaGS) [[2026-12-03_radar_ExRaGS_Explaining_Radar_Observ|nguồn]].
- Sửa chi tiết 3D Gaussian (AGPO) [[2026-12-03_radar_AGPO_Anchor-guided_progressive|nguồn]]; chọn cách sinh lỗi giả cho phát hiện bất thường 3D không cần nhãn [[2026-12-03_radar_A_Label-Free_Rule_for_Choosing|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera (chi tiết)|Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera — chi tiết]]

## Nguồn (17)
- [[2026-12-03_radar_AGPO_Anchor-guided_progressive|AGPO: Anchor-guided progressive optimization for enhancing 3D Gaussian representations]] · [link](https://arxiv.org/abs/2612.02955) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_ARC3D_Agentic_Reconstruction_o|ARC3D: Agentic Reconstruction of Complete and Decomposable 3D Environments]] · [link](https://arxiv.org/abs/2612.02599) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_A_Label-Free_Rule_for_Choosing|A Label-Free Rule for Choosing Between Fixed, Shaped, and Adaptive Pseudo-Anomaly Sampling in 3D Anomaly Detection]] · [link](https://arxiv.org/abs/2612.02950) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_ExRaGS_Explaining_Radar_Observ|ExRaGS: Explaining Radar Observations with Gaussian Splatting for Scene Reconstruction and Synthesis]] · [link](https://arxiv.org/abs/2612.02961) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_GRACE_Generalizable_Reconstruc|GRACE: Generalizable Reconstruction Across Cameras and Environments]] · [link](https://arxiv.org/abs/2612.03061) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_VersionGS_Compact_and_Motion-R|VersionGS: Compact and Motion-Robust Dynamic Gaussian Splatting via Versioned Gaussians]] · [link](https://arxiv.org/abs/2611.33374) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Synchronizing_Cameras_via_3D_O|Synchronizing Cameras via 3D Object Relationships]] · [link](https://arxiv.org/abs/2611.33387) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Recall4D_Forgetting_Not_Misali|Recall4D: Forgetting, Not Misalignment, Limits Long-Horizon Feed-Forward 4D Reconstruction]] · [link](https://arxiv.org/abs/2611.33655) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Linear-Time_Online_Visual_Geom|Linear-Time Online Visual Geometry Transformer with Hybrid Architecture]] · [link](https://arxiv.org/abs/2611.33650) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FoamSurf_A_Voronoi-Surfel_Repr|FoamSurf: A Voronoi-Surfel Representation for Differentiable Rendering]] · [link](https://arxiv.org/abs/2611.33462) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ArtTet_Watertight_Part_Meshes_|ArtTet: Watertight Part Meshes of Articulated Objects from Rigid-Body Rules and Partitioned Marching Tetrahedra]] · [link](https://arxiv.org/abs/2611.33382) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ArtKit_Motion-Driven_Re-Segmen|ArtKit: Motion-Driven Re-Segmentation and Link Re-Generation for Articulated Objects from RGB-D Video]] · [link](https://arxiv.org/abs/2611.33403) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Real_Cameras_are_Radiometric|Real Cameras are Radiometric]] · [link](https://arxiv.org/abs/2611.25265) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Infer3D_Inverse_Generative_Mod|Infer3D: Inverse Generative Modeling Enables Robust 3D Reconstruction]] · [link](https://arxiv.org/abs/2611.25061) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HDR-GS_Efficient_High_Dynamic_|HDR-GS: Efficient High Dynamic Range Novel View Synthesis at 1000x Speed via Gaussian Splatting]] · [link](https://arxiv.org/abs/2405.15125) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Do_Deep_Stereo_Models_Learn_Sh|Do Deep Stereo Models Learn Shape Priors?]] · [link](https://arxiv.org/abs/2611.25113) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Accord_Universal_Online_Metric|Accord: Universal Online Metric Localization and Dense Mapping from one Camera and an IMU]] · [link](https://arxiv.org/abs/2611.25279) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Vision 3D, Hình học & Tái tạo Hình ảnh]]
- [[Radar — 4. Đồ họa 3D & Gaussian Splatting]]