---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Google GNM Head
- 3D Gaussian Splatting
- E-SDS
- Compositional Inverse Rendering
- EA-IID
- GAMES
- Construct3R
- CHASER
updated: '2026-12-21'
status: draft
source_count: 9
---

# Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D

> 📄 Thông tin · 9 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Google phát hành miễn phí hệ sinh thái mô hình người 3D GNM (Generative Anthropometric Model), bao gồm GNM Head và bộ suy luận GNM Prediction.
- Chuyển đổi trực tiếp lưới 3D PBR sang biểu diễn 3D Gaussian Splatting (3DGS) dựa trên triplane tái chiếu sáng, sẵn sàng cho truyền tải video.
- E-SDS bổ sung bộ đánh giá năng lượng (energy critic) trong VAE để khắc phục lỗi bề mặt phẳng và mất tính nhất quán 3D trong sinh ảnh 3D từ văn bản.
- Khung CIR (Compositional Inverse Rendering) hợp nhất thông tin chiếu sáng và phản xạ từ nhiều vật thể trong cảnh theo nguyên lý quang học.
- EA-IID tách biệt albedo bất biến và shading phụ thuộc độ phơi sáng để phục hồi ảnh thiếu sáng hoặc thừa sáng.
- TVGS cải tiến nén 3DGS động với kỹ thuật dịch chuyển mỏ neo (anchor moving) và đóng gói triplane vào định dạng video YUV.
- GAMES tái tạo cảnh 3D có khả năng tương tác và chỉnh sửa từ ảnh RGB đa góc nhìn thông qua đồ thị phân cấp cảnh.
- Construct3R và CHASER nâng cao khả năng tái tạo 3D chuỗi dài và định vị con người - môi trường theo tọa độ mét thực tế.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D (chi tiết)|Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D — chi tiết]]

## Nguồn (9)
- [[2026-12-19_radar_Efficient_Conversion_of_3D_PBR|Efficient Conversion of 3D PBR Meshes to a Relightable Triplane-Based 3D Gaussian Splatting Representation for Transmission]] · [link](https://arxiv.org/abs/2612.27441) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_E-SDS_Energy-guided_Score_Dist|E-SDS: Energy-guided Score Distillation Sampling for Realistic Text-to-3D Synthesis]] · [link](https://arxiv.org/abs/2612.27926) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Compositional_Inverse_Renderin|Compositional Inverse Rendering: Objects as Imperfect Light Probes]] · [link](https://arxiv.org/abs/2612.27394) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_EA-IID_Exposure-Aware_Intrinsi|EA-IID: Exposure-Aware Intrinsic Image Decomposition for Exposure Correction]] · [link](https://arxiv.org/abs/2612.23714) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Anchor_Tracking_and_Prediction|Anchor Tracking and Prediction with Triplane Channel-to-Spatial Mapping for Dynamic Gaussian Splatting Compression]] · [link](https://arxiv.org/abs/2612.23390) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-21_radar_googleGNM|google/GNM]] · [link](https://github.com/google/GNM)
- [[2026-12-17_radar_GAMES_Hierarchical_Graph-Guide|GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images]] · [link](https://arxiv.org/abs/2612.23639) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Construct3R_Constructivist_Per|Construct3R: Constructivist Perception for Long-Sequence 3D Reconstruction]] · [link](https://arxiv.org/abs/2612.23658) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CHASER_Consistent_Human-Anchor|CHASER: Consistent Human-Anchored Metric Reconstruction of People, Scene and Camera with Motion Priors]] · [link](https://arxiv.org/abs/2612.23448) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera]]
- [[Radar — Vision 3D, Hình học & Tái tạo Hình ảnh]]