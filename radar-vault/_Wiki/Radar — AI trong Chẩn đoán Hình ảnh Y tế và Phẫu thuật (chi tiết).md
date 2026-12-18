---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# AI trong Chẩn đoán Hình ảnh Y tế và Phẫu thuật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Chẩn đoán Hình ảnh Y tế và Phẫu thuật]] · 8 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Radar — Ứng dụng AI trong Y tế, Khoa học & Đời sống|Ứng dụng AI trong y tế]] tập trung mạnh vào việc tối ưu chi phí tính toán, độ tin cậy và khả năng thích ứng miền dữ liệu. Bài báo 1 giải quyết sự dịch chuyển phân phối dữ liệu (domain shift) giữa các bệnh viện bằng cách căn chỉnh không gian ẩn từ mô hình VAE, khôi phục độ chính xác đến ~92% chỉ với 20–40% dữ liệu đích được gán nhãn. Trong phân vùng ảnh Y tế 3D, kiến trúc MinuNet ứng dụng depthwise-separable convolution kết hợp với bộ lập kế hoạch nhận biết tính bất đẳng hướng (anisotropy-aware planner) giúp cắt giảm tối đa chi phí suy luận nhưng vẫn giữ nguyên hoặc cải thiện chỉ số Dice trên các tập dữ liệu KiTS và BraTS.

Đối với thị giác trong phẫu thuật và nha khoa, SurgJev giới thiệu cơ chế đọc kết quả trực tiếp từ các lớp trung gian (intermediate-layer ensembling) của VLM thay vì giải mã chuỗi tự hồi quy, giúp tăng 4.91–7.06 điểm accuracy và giảm thời gian phản hồi. Mô hình Oral3R sử dụng học hình học đa miền lũy tiến để dựng lại hình học nha chu 3D chính xác từ 5 bức ảnh chụp thông thường. Bên cạnh đó, các nghiên cứu khác đóng góp phương pháp tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] CHD (bệnh tim bẩm sinh) duy trì đúng cấu trúc giải phẫu (Bài 3), hệ thống dữ liệu [[Radar — AI trong Chẩn đoán Hình ảnh Y tế và Phẫu thuật|SemiColon]] sản xuất video nội soi đại tràng chuẩn hóa (Bài 56), chẩn đoán bệnh nhãn khoa học theo ngữ cảnh ([[Radar — AI trong Chẩn đoán Hình ảnh Y tế và Phẫu thuật|VICOD]] - Bài 11), và đánh giá khả năng dự đoán các bước phẫu thuật tương lai của mô hình thế giới V-JEPA (Bài 22).

---

## Nguồn (8)
- [[2026-12-17_radar_Variational_Autoencoder-Based_|Variational Autoencoder-Based Latent Space Alignment for Weakly Supervised Domain Adaptation in Chest X-Ray Classification]] · [link](https://arxiv.org/abs/2612.23164) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Synthesizing_Congenital_Heart_|Synthesizing Congenital Heart Anatomies by Structure-Wise Shape Interpolation]] · [link](https://arxiv.org/abs/2612.23652) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Oral3R_Feed-Forward_3D_Dental_|Oral3R: Feed-Forward 3D Dental Surface Reconstruction From Five Intra-Oral Photos]] · [link](https://arxiv.org/abs/2612.23706) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_MinuNet_Efficiency-driven_desi|MinuNet: Efficiency-driven design for volumetric medical image segmentation]] · [link](https://arxiv.org/abs/2612.23222) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Visual_In-Context_Learning_for|Visual In-Context Learning for Ophthalmic Diagnosis]] · [link](https://arxiv.org/abs/2612.23613) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Rollout_or_Routine_A_Frozen_V-|Rollout or Routine? A Frozen V-JEPA Predictor versus Workflow Priors for Surgical Step Anticipation]] · [link](https://arxiv.org/abs/2612.23371) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SurgJev_System_One_Surgical_VQ|SurgJev: System One Surgical VQA Model with Intermediate-Layer Ensembling]] · [link](https://arxiv.org/abs/2612.23356) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SemiColon_Learning_Colonoscopy|SemiColon: Learning Colonoscopy Geometry and Materials from Rendered Supervision]] · [link](https://arxiv.org/abs/2612.23533) · 📅 Wed, 16 Dec 2026 00:00:00 -0500