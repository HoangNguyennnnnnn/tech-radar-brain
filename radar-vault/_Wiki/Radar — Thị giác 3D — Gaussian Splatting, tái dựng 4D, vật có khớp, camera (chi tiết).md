---
source_count: 22
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera]] · 22 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

12 bài arXiv về tái dựng và biểu diễn 3D.

- VersionGS: [[Gaussian Splatting]] động gọn và chịu chuyển động nhanh nhờ 'Gaussian có phiên bản' — các phương pháp hiện có tụt 1,1–4,0 dB PSNR ở cảnh múa nhanh. [[2026-11-27_radar_VersionGS_Compact_and_Motion-R|nguồn]]
- Đồng bộ nhiều video quay cùng một sự kiện động qua quan hệ giữa các vật thể 3D thay vì bằng chứng mức pixel. [[2026-11-27_radar_Synchronizing_Cameras_via_3D_O|nguồn]]
- Recall4D: trên [[Radar — VLM cho video và suy luận không gian|video dài]], chính sự [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] chứ không phải lệch căn chỉnh giữa cửa sổ giới hạn [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|tái dựng 4D]] feed-forward. [[2026-11-27_radar_Recall4D_Forgetting_Not_Misali|nguồn]]
- [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|Transformer]] hình học thị giác trực tuyến, thời gian tuyến tính, kiến trúc lai cho [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|tái dựng 3D]] từ video (StreamVGGT phải cache mọi token cũ nên chi phí tăng bậc hai). [[2026-11-27_radar_Linear-Time_Online_Visual_Geom|nguồn]]
- FoamSurf: biểu diễn Voronoi-surfel cho render khả vi cảnh nằm trong môi trường tán xạ (nước, sương mù, khói). [[2026-11-27_radar_FoamSurf_A_Voronoi-Surfel_Repr|nguồn]]
- ArtTet: tái dựng [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|vật có khớp]] thành mesh kín cho từng phần cứng kèm các khớp, từ quan sát đa góc ở hai trạng thái. [[2026-11-27_radar_ArtTet_Watertight_Part_Meshes_|nguồn]]
- ArtKit: tái phân đoạn theo chuyển động và tái sinh liên kết để dựng mô hình [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|vật có khớp]] (cây động học, loại khớp) từ video RGB-D. [[2026-11-27_radar_ArtKit_Motion-Driven_Re-Segmen|nguồn]]
- 'Real Cameras are Radiometric': mô hình camera radiometric nâng mọi mô hình hình học trung tâm thêm khẩu độ hữu hạn, mặt lấy nét tự do và vignetting tổng quát. [[2026-11-21_radar_Real_Cameras_are_Radiometric|nguồn]]
- Infer3D: mô hình sinh nghịch đảo cho [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|tái dựng 3D]] bền ở góc nhìn lạ hoặc cực đoan, theo chiến lược suy luận từ trên xuống như nhận thức người. [[2026-11-21_radar_Infer3D_Inverse_Generative_Mod|nguồn]]
- HDR-GS: tổng hợp góc nhìn mới dải động cao (HDR) nhanh gấp 1.000 lần bằng [[Gaussian Splatting]]. [[2026-11-21_radar_HDR-GS_Efficient_High_Dynamic_|nguồn]]
- Mô hình stereo sâu có học tiên nghiệm hình dạng không — biên vật thể khi bằng chứng ảnh cục bộ mơ hồ. [[2026-11-21_radar_Do_Deep_Stereo_Models_Learn_Sh|nguồn]]
- Accord: định vị theo thước đo thật và lập bản đồ dày trực tuyến từ một camera cộng IMU. [[2026-11-21_radar_Accord_Universal_Online_Metric|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv (3/12) về dựng và sửa cảnh 3D.

- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|AGPO]] tối ưu dần theo điểm neo để sửa chi tiết hỏng, lỗi hình học và màu không ổn định giữa các góc nhìn của biểu diễn 3D Gaussian [[2026-12-03_radar_AGPO_Anchor-guided_progressive|nguồn]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|ARC3D]]: agent LLM dựng lại cảnh đường phố ngoài trời từ video nhiều góc và [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]] thành mô hình 3D đầy đủ (cả phần bị che) và tách được từng vật [[2026-12-03_radar_ARC3D_Agentic_Reconstruction_o|nguồn]]
- PHT: 3 chỉ số không cần nhãn để chọn cách sinh lỗi giả (cố định, định hình hay thích ứng) khi huấn luyện bộ [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|phát hiện bất thường 3D]] [[2026-12-03_radar_A_Label-Free_Rule_for_Choosing|nguồn]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|ExRaGS]]: dựng cảnh và mô phỏng cảm biến radar cho xe tự hành bằng [[Gaussian Splatting]], tách hình học cảnh khỏi hiệu ứng tạo ảnh [[2026-12-03_radar_ExRaGS_Explaining_Radar_Observ|nguồn]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|GRACE]]: mô hình dựng 3D một lượt khái quát được cho nhiều loại camera (cả góc rộng) và nhiều môi trường [[2026-12-03_radar_GRACE_Generalizable_Reconstruc|nguồn]]

**🔄 Bổ sung cập nhật mới:**
- TV-GS: biểu diễn không gian 3DGS dưới dạng các mặt phẳng 2D (triplane video), tận dụng các bộ mã hóa video 2D tiêu chuẩn để truyền tải dữ liệu thể tích động hiệu quả.
- PivotSplat: tận dụng mô hình thị giác nền tảng (VFM) bị đóng băng để dự đoán tham số camera và độ sâu, gộp các token 3D dư thừa theo độ tương đồng và giải mã thuộc tính Gaussian, giảm thời gian huấn luyện xuống 60 giờ GPU.
- RigidPE: xem mỗi token như một vật thể cứng với tư thế SE(3) trong Multi-View Transformers, bảo toàn chính xác quan hệ không gian tương đối với chi phí tính toán tuyến tính.
- Bản đồ đối tượng 3D từ nhiều góc nhìn: chuyển đổi việc liên kết danh tính đối tượng thành bài toán [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]] Minimum Cost Multicut, vượt trội hơn các phương pháp heuristic truyền thống trên môi trường chưa từng thấy.
- Semantics from Structure: chắt lọc tri thức hai chiều giữa trường bức xạ (radiance field) và bộ mã hóa ảnh để học biểu diễn ngữ cảnh đa góc nhìn đồng nhất mà không cần data augmentation hay tập dữ liệu siêu lớn.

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