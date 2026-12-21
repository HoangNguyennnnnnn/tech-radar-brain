---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D]] · 9 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Lĩnh vực [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính|đồ họa máy tính]] và thị giác 3D đón nhận nhiều công cụ và phương pháp mới. Google chính thức mở mã nguồn hệ sinh thái GNM (mã giấy phép Apache 2.0), khởi đầu với GNM Head – mô hình thống kê 3D độ phân giải cao của đầu người – cùng bộ công cụ suy luận đơn sắc GNM Prediction. Hệ sinh thái này hứa hẹn làm chuẩn mực mới cho đồ họa máy tính và generative AI.

Để phục vụ truyền tải tài nguyên 3D, một nghiên cứu mới giới thiệu phương pháp chuyển đổi trực tiếp các lưới 3D PBR phức tạp sang dạng 3D Gaussian Splatting (3DGS) dựa trên triplane tái chiếu sáng. Bằng cách giám sát tia cắt lưới thay vì render đa góc nhìn tốn kém, phương pháp này tạo ra biểu diễn nhỏ gọn hơn và giữ nguyên đặc tính vật liệu BRDF (albedo, độ nhám, độ kim loại). Trong khi đó, khung TVGS tối ưu hóa nén 3DGS động bằng cách cho phép mỏ neo di chuyển theo thời gian (anchor moving), dự báo vị trí và đóng gói đặc trưng triplane thành định dạng video YUV tiêu chuẩn.

Trong bài toán sinh 3D từ văn bản (Text-to-3D), phương pháp Energy-Guided SDS (E-SDS) giải quyết góc nhìn bất nhất và hiện tượng phẳng hình bằng cách đưa vào một bộ đánh giá năng lượng (energy critic) trong VAE. Với bài toán hoàn nguyên ánh sáng, Compositional Inverse Rendering (CIR) coi mọi vật thể trong cảnh là một đầu đo ánh sáng không hoàn hảo và hợp nhất các đề xuất chiếu sáng bằng phép nén biến thiên ngược (inverse-variance fusion). Đối với xử lý ảnh, EA-IID ứng dụng bóc tách ảnh nội tại để phân tách albedo bất biến và shading phụ thuộc phơi sáng, giúp phục hồi chất lượng hình ảnh bị thừa hoặc thiếu sáng.

Về tái tạo cảnh phức tạp, khung agentic GAMES xây dựng đồ thị cảnh phân cấp để tinh chỉnh hình học và vị trí vật thể theo thứ tự cha-con, tạo ra cảnh 3D có thể chỉnh sửa từng bộ phận. Mô hình Construct3R ứng dụng thuyết nhận thức kiến tạo để xây dựng bộ nhớ không gian tích lũy cho chuỗi 3D dài. Cuối cùng, CHASER kết hợp prior chuyển động sinh với prior hình học để tái tạo đồng thời chuyển động con người, hình học cảnh và quỹ đạo camera trong cùng một hệ tọa độ mét thực tế từ video đơn sắc.

---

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