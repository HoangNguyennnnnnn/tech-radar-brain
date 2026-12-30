---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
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
- 3D Gaussian Splatting
updated: '2026-12-30'
status: draft
source_count: 22
---

# Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera

> 🔬 Nghiên cứu · 22 nguồn · 🗓 🔄 Cập nhật 2026-12-17

## Điểm chính

- Khung TV-GS nén dữ liệu 3DGS động thành các video triplane tương thích trực tiếp với chuẩn nén 2D.
- RigidPE mã hóa vị trí 3D dưới dạng phép biến đổi hình học SE(3) giúp cải thiện độ chính xác cho Multi-View Transformer.
- PivotSplat tổng hợp 3DGS dạng feed-forward từ nhiều góc nhìn dày đặc không cần tối ưu hóa riêng từng cảnh.
- Phương pháp Minimum Cost Multicut giải quyết triệt để bài toán định danh đối tượng 3D đa góc nhìn mà không phụ thuộc vào mô hình end-to-end.
- Kỹ thuật Distillation với Feature Fields giúp học biểu diễn không giám sát từ dữ liệu góc nhìn hạn chế dựa trên tiền đề hình học 3D.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera (chi tiết)|Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera — chi tiết]]

## Nguồn (22)
- [[2026-12-17_radar_TV-GS_Triplane_Video-based_Dyn|TV-GS: Triplane Video-based Dynamic 3D Gaussian Splatting Representation for 2D Video Coding]] · [link](https://arxiv.org/abs/2612.23454) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Rigid_Positional_Encoding_for_|Rigid Positional Encoding for Multi-View Transformers]] · [link](https://arxiv.org/abs/2612.23668) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_PivotSplat_Geometrically_Accur|PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views]] · [link](https://arxiv.org/abs/2612.23577) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Learning_Affinities_Optimizing|Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping]] · [link](https://arxiv.org/abs/2612.23742) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Semantics_from_Structure_Unsup|Semantics from Structure: Unsupervised Representation Learning from Multi-View Images via Distillation with Feature Fields]] · [link](https://arxiv.org/abs/2612.23249) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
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
- [[Radar — Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting]]
- [[Radar — Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D]]
- [[Gaussian Splatting]]
- [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian (chi tiết)]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]