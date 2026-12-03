---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Gaussian Splatting", "tái dựng 3D", "tái dựng 4D", "vật có khớp", "SLAM"]
updated: 2026-12-03
status: draft
source_count: 12
---

# Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera

> 🔬 Nghiên cứu · 12 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Gaussian Splatting: cảnh động chuyển động nhanh — phương pháp hiện có tụt 1,1–4,0 dB PSNR ở cảnh múa nhanh (VersionGS) [[2026-11-27_radar_VersionGS_Compact_and_Motion-R|nguồn]]; HDR nhanh gấp 1.000 lần (HDR-GS) [[2026-11-21_radar_HDR-GS_Efficient_High_Dynamic_|nguồn]]; môi trường tán xạ như nước, sương, khói (FoamSurf) [[2026-11-27_radar_FoamSurf_A_Voronoi-Surfel_Repr|nguồn]].
- Tái dựng từ video: trên video dài, chính sự quên giới hạn tái dựng 4D feed-forward (Recall4D) [[2026-11-27_radar_Recall4D_Forgetting_Not_Misali|nguồn]]; transformer hình học trực tuyến thời gian tuyến tính [[2026-11-27_radar_Linear-Time_Online_Visual_Geom|nguồn]]; đồng bộ nhiều video qua quan hệ vật thể 3D [[2026-11-27_radar_Synchronizing_Cameras_via_3D_O|nguồn]].
- Vật có khớp: dựng mesh kín và khớp từ hai trạng thái (ArtTet) [[2026-11-27_radar_ArtTet_Watertight_Part_Meshes_|nguồn]]; dựng cây động học từ video RGB-D (ArtKit) [[2026-11-27_radar_ArtKit_Motion-Driven_Re-Segmen|nguồn]].
- Camera và hình học: mô hình camera radiometric [[2026-11-21_radar_Real_Cameras_are_Radiometric|nguồn]]; tái dựng ở góc nhìn cực đoan (Infer3D) [[2026-11-21_radar_Infer3D_Inverse_Generative_Mod|nguồn]]; stereo có học tiên nghiệm hình dạng không [[2026-11-21_radar_Do_Deep_Stereo_Models_Learn_Sh|nguồn]]; định vị thước đo thật từ một camera cộng IMU (Accord) [[2026-11-21_radar_Accord_Universal_Online_Metric|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera (chi tiết)|Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera — chi tiết]]

## Nguồn (12)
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
