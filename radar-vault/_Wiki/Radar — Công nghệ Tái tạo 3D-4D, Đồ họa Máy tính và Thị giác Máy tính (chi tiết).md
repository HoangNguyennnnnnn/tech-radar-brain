---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-02
status: draft
source_count: 8
---

# Công nghệ Tái tạo 3D/4D, Đồ họa Máy tính và Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]] · 8 nguồn · 🗓 2026-07-02

## Tổng hợp đầy đủ

- Các bước tiến mới trong công nghệ tái tạo không gian và xử lý hình ảnh động:
  - **Tái tạo hình học 4D:** Khung **Ground4D** giải quyết bài toán dựng cảnh 4D động từ một video đơn nhãn duy nhất. Hệ thống hoạt động qua hai giai đoạn: khởi tạo hình học nhất quán đa góc nhìn bằng cách tận dụng mô hình nền tảng 3D (VGGT) không cần huấn luyện, sau đó tinh chỉnh bằng Dynamic Gaussian Splatting thông qua kết xuất vi phân (differentiable rendering). Phương pháp này giúp bảo toàn cấu trúc hình học nhất quán theo thời gian và hỗ trợ kết xuất tại các mốc thời gian tùy ý.
  - **Số hóa kiến trúc phức tạp:** Khung **RefGlass-GS** được thiết kế chuyên biệt để số hóa các tòa nhà có mặt dựng bằng kính phản quang – đối tượng vốn gây biến dạng hình học lớn cho các phương pháp tái tạo truyền thống. Hệ thống kết hợp thuật toán phân vùng tấm kính dựa trên ước lượng MAP, tối ưu hóa quỹ đạo bay của UAV để thu thập dữ liệu phản xạ, và tích hợp mạng MLP Phản xạ (Reflection MLP) vào Gaussian Splatting để mô phỏng chính xác các phản xạ cận trường tần số cao. Kết quả thực tế cho thấy mIoU phân vùng tấm kính tăng 0,1927 so với các phương pháp SOTA.
  - **Truyền phát video tương tác:** **DLGStream** giới thiệu một biểu diễn video tự do (FVV) tích hợp đặc trưng ngôn ngữ từ CLIP. Để vượt qua rào cản về dung lượng khung hình và tốc độ khung hình (FPS) của FVV, DLGStream đề xuất cấu trúc Gaussian ngôn ngữ động độ đục kép (dual-opacity) để tối ưu hóa độc lập thuộc tính màu sắc và ngôn ngữ, kết hợp trường biến dạng dựa trên nội suy để giảm dư thừa thời gian và tăng FPS thông qua nội suy khung hình 4D.
  - **Chiếu sáng lại video dài:** **HorizonRelight** giải quyết lỗi đứt gãy ánh sáng tại ranh giới các phân đoạn (chunk boundaries) khi thực hiện chiếu sáng lại video dài bằng mô hình khuếch tán. Bằng cách định nghĩa lại tác vụ dưới dạng dịch chuyển miền ẩn có điều kiện thời gian, hệ thống truyền dẫn các latent của miền mục tiêu qua ranh giới phân đoạn và áp dụng cơ chế tự điều kiện hóa miền mục tiêu bị che (masked target-domain self-conditioning) trong quá trình huấn luyện.
  - **Khuếch tán không gian ẩn cấu trúc:** Khung **Patch-PODiff-ViT** thay thế bộ tự mã hóa phi tuyến tính (nonlinear autoencoder) bằng phép phân tích Proper Orthogonal Decomposition (POD) phân đoạn cố định để định nghĩa không gian ẩn. Do bộ giải mã là tuyến tính và trực chuẩn, độ bất định của các hệ số ẩn có thể được lan truyền trực tiếp thành phương sai dự báo trong không gian vật lý mà không cần ước lượng Monte Carlo, giúp tiết kiệm bộ nhớ và tài nguyên tính toán trên các tác vụ siêu độ phân giải ảnh y tế và tự nhiên.
  - **Thị giác máy tính nâng cao:** Nghiên cứu **SciFlow** giới thiệu phương pháp tự giám sát giúp cải thiện khả năng tổng quát hóa ước lượng dòng quang học (optical flow) từ miền tổng hợp sang miền thực tế bằng cách áp dụng nhiễu ngữ nghĩa chéo. Khung **SFDNet** đề xuất mô-đun phân tách phổ thích ứng (ASD) để phát hiện vật thể nhỏ bằng cách loại bỏ nhiễu nền ở các phổ tần số khác nhau. Cuối cùng, **PEC-CIR** giới thiệu kiến trúc Planner-Executor-Critic giúp cải thiện độ chính xác truy xuất hình ảnh tổng hợp bằng cách lập kế hoạch và tự đánh giá các câu truy vấn trước khi thực hiện tìm kiếm.

## Nguồn (8)
- [[2026-07-02_radar_SciFlow_Semantic_Cross_Interfe|SciFlow: Semantic Cross Interference for Self-Supervised Optical Flow Domain Generalization]] · [link](https://arxiv.org/abs/2606.29004) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_HorizonRelight_Relighting_Long|HorizonRelight: Relighting Long-horizon Videos Consistently via Diffusion Transformers]] · [link](https://arxiv.org/abs/2606.29095) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Ground4D_Consistency-Aware_4D_|Ground4D: Consistency-Aware 4D Reconstruction from Monocular Video]] · [link](https://arxiv.org/abs/2606.28828) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_RefGlass-GS_A_UAV-Enabled_Fusi|RefGlass-GS: A UAV-Enabled Fusion Framework for Photorealistic, Semantic and Interactive Digitization of Reflective Glass Facades via Gaussian Splatting]] · [link](https://arxiv.org/abs/2606.28826) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Adaptive_Spectrum-Aware_Featur|Adaptive Spectrum-Aware Feature Disentangled Network for Small Object Detection]] · [link](https://arxiv.org/abs/2606.29029) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Patch-PODiff-ViT_Structured_La|Patch-PODiff-ViT: Structured Latent Diffusion with Patchwise POD for Super-Resolution and Uncertainty Quantification]] · [link](https://arxiv.org/abs/2606.31290) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_DLGStream_Dynamic_Language-emb|DLGStream: Dynamic Language-embedded Guassian Splatting for Open-vocabulary Enabled Free-viewpoint Video Streaming]] · [link](https://arxiv.org/abs/2606.28840) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Thinking_Before_Retrieving_Rob|Thinking Before Retrieving: Robust Zero-Shot Composed Image Retrieval via Strategic Planning and Self-Criticism]] · [link](https://arxiv.org/abs/2606.31222) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
