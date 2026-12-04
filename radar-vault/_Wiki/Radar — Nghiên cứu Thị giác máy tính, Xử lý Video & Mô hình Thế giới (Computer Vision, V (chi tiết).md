---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-18'
---

# Nghiên cứu Thị giác máy tính, Xử lý Video & Mô hình Thế giới (Computer Vision, V — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Thị giác máy tính, Xử lý Video & Mô hình Thế giới (Computer Vision, V]] · 7 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **Khảo sát Phân tích Cảnh quan Toàn cảnh (Bài 20)**: Bài báo khảo sát sự phát triển của kỹ thuật phân tích ảnh toàn cảnh (panoramic), từ các phương pháp thích ứng dựa trên phép chiếu, kỹ thuật giảm méo hình học, đến các mô hình nền tảng gốc hình cầu (sphere-native) và mã hóa nhận biết hình học. Nghiên cứu chỉ ra mâu thuẫn cốt lõi hiện nay: chưa có phương pháp nào đồng thời đạt được tính bất biến hình cầu nghiêm ngặt và khả năng tái sử dụng hoàn toàn trọng số của các mô hình nền tảng phối cảnh được huấn luyện trước.
- **SIFT cho Mô hình Khuếch tán Video (Bài 28)**: Để khắc phục lỗi "vướng víu chuyển động" (motion entanglement - sự kết hợp ngoài ý muốn giữa chuyển động của camera và vật thể) trong các mô hình video AI, nghiên cứu đề xuất SIFT (Self-Imagination Fine-Tuning). Phương pháp này cho phép mô hình tự học từ các video do chính nó tạo ra thay vì tái cấu trúc trực tiếp từ video thực tế, kết hợp giám sát phân biệt nhận biết chuyển động để cải thiện tính chân thực vật lý.
- **Sai số tích lũy trong Graph World Models (Bài 29)**: Nghiên cứu phân tích hiện tượng sai số tích lũy dài hạn (long-horizon rollout error) trong các Mô hình Thế giới Đồ thị (GWMs) dùng cho lập kế hoạch. Nhóm tác giả đề xuất "Error-Aware GWM" kết hợp điều chuẩn phổ (spectral regularization), tính nhất quán của quá trình rollout và gán trọng số cho các nút quan trọng để ngăn chặn sự phân kỳ sai số mà vẫn giữ nguyên độ chính xác dự báo.
- **MemoBench (Bài 34)**: Giới thiệu bộ benchmark chẩn đoán MemoBench tập trung vào mô hình biến mất-và-xuất hiện lại (disappear-and-reappear) của vật thể trong môi trường động. Bộ dữ liệu gồm 360 clip thực tế và tổng hợp, đánh giá khả năng duy trì nhất quán bộ nhớ của 8 mô hình video tiên tiến nhất hiện nay khi vật thể bị che khuất và thay đổi trạng thái vật lý trước khi xuất hiện lại.
- **Structured-Li-GS (Bài 40)**: Phát triển khung [[Radar — Nghiên cứu AI- Thị giác máy tính, Gaussian Splatting và định vị không gian|Gaussian Splatting]] 3D cấu trúc tích hợp dữ liệu [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]]-inertial-visual [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera|SLAM]]. Bằng cách neo giữ các phần tử Gaussian nguyên bản trên các đám mây điểm được lấy mẫu phân đoạn và tối ưu hóa các tham số elip từ hình học bề mặt cục bộ, phương pháp này đạt được chất lượng tái tạo 3D độ trung thực cao với kích thước mô hình nhỏ gọn và số lượng phần tử Gaussian ít hơn.
- **TEP-SAM (Bài 47)**: Đề xuất khung Temporal-Emerged Prompting cho Segment Anything Model (TEP-SAM) nhằm phát hiện và phân đoạn các mục tiêu hồng ngoại siêu nhỏ trong chuỗi video có tỷ lệ tín hiệu trên nhiễu (SNR) cực thấp. Phương pháp hoạt động bằng cách mô hình hóa đồng thời các mẫu chuyển động toàn cục và sai lệch chuyển động cục bộ để tạo ra các gợi ý động cho mô hình SAM.
- **MASS cho Nội suy Khung hình Video (Bài 59)**: Đề xuất Motion-Aligned Selective Scan (MASS), cải tiến cơ chế quét đặc trưng của các mô hình không gian trạng thái (SSM) từ lưới không gian tĩnh sang các quỹ đạo chuyển động động được dẫn dắt bởi dòng chảy quang học (optical flow), giúp cải thiện đáng kể hiệu năng nội suy khung hình video (VFI) trong các kịch bản chuyển động lớn và phức tạp.

---

## Nguồn (7)
- [[2026-06-30_radar_Panoramic_Scene_Analysis_A_Sur|Panoramic Scene Analysis: A Survey from Distortion-Aware Engineering to Sphere-Native Foundation Modeling]] · [link](https://arxiv.org/abs/2606.27745) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_SIFT_Self-Imagination_Fine-Tun|SIFT: Self-Imagination Fine-Tuning for Physically Plausible Motion in Video Diffusion Models]] · [link](https://arxiv.org/abs/2606.27741) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Understanding_Rollout_Error_in|Understanding Rollout Error in Graph World Models]] · [link](https://arxiv.org/abs/2606.27780) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_MemoBench_Benchmarking_World_M|MemoBench: Benchmarking World Modeling in Dynamically Changing Environments]] · [link](https://arxiv.org/abs/2606.27537) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Structured-Li-GS_Structured_3D|Structured-Li-GS: Structured 3D Gaussians Splatting with LiDAR Incorporation and Spatial Constraints]] · [link](https://arxiv.org/abs/2606.27509) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Temporal-Emerged_Prompting_for|Temporal-Emerged Prompting for Segment Anything in Multiframe Infrared Small Target Detection]] · [link](https://arxiv.org/abs/2606.27655) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_MASS_Motion-Aligned_Selective_|MASS: Motion-Aligned Selective Scan for Refinement in Flow-Based Video Frame Interpolation]] · [link](https://arxiv.org/abs/2606.27718) · 📅 Mon, 29 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính]]
- [[Radar — Công nghệ Tạo sinh và Chỉnh sửa Hình ảnh-Video]]