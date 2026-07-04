---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-07-04
status: draft
source_count: 19
---

# Công nghệ Tái tạo 3D/4D, Đồ họa Máy tính và Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]] · 19 nguồn · 🗓 2026-07-04

## Tổng hợp đầy đủ

# BẢN CẬP NHẬT

## 1. Các bước tiến mới trong công nghệ tái tạo không gian và xử lý hình ảnh động
- **Tái tạo hình học 4D:** Khung **Ground4D** giải quyết bài toán dựng cảnh 4D động từ một video đơn nhãn duy nhất. Hệ thống hoạt động qua hai giai đoạn: khởi tạo hình học nhất quán đa góc nhìn bằng cách tận dụng mô hình nền tảng 3D (VGGT) không cần huấn luyện, sau đó tinh chỉnh bằng Dynamic Gaussian Splatting thông qua kết xuất vi phân (differentiable rendering). Phương pháp này giúp bảo toàn cấu trúc hình học nhất quán theo thời gian và hỗ trợ kết xuất tại các mốc thời gian tùy ý.
- **Số hóa kiến trúc phức tạp:** Khung **RefGlass-GS** được thiết kế chuyên biệt để số hóa các tòa nhà có mặt dựng bằng kính phản quang – đối tượng vốn gây biến dạng hình học lớn cho các phương pháp tái tạo truyền thống. Hệ thống kết hợp thuật toán phân vùng tấm kính dựa trên ước lượng MAP, tối ưu hóa quỹ đạo bay của UAV để thu thập dữ liệu phản xạ, và tích hợp mạng MLP Phản xạ (Reflection MLP) vào Gaussian Splatting để mô phỏng chính xác các phản xạ cận trường tần số cao. Kết quả thực tế cho thấy mIoU phân vùng tấm kính tăng 0,1927 so với các phương pháp SOTA.
- **Truyền phát video tương tác:** **DLGStream** giới thiệu một biểu diễn video tự do (FVV) tích hợp đặc trưng ngôn ngữ từ CLIP. Để vượt qua rào cản về dung lượng khung hình và tốc độ khung hình (FPS) của FVV, DLGStream đề xuất cấu trúc Gaussian ngôn ngữ động độ đục kép (dual-opacity) để tối ưu hóa độc lập thuộc tính màu sắc và ngôn ngữ, kết hợp trường biến dạng dựa trên nội suy để giảm dư thừa thời gian và tăng FPS thông qua nội suy khung hình 4D.
- **Chiếu sáng lại video dài:** **HorizonRelight** giải quyết lỗi đứt gãy ánh sáng tại ranh giới các phân đoạn (chunk boundaries) khi thực hiện chiếu sáng lại video dài bằng mô hình khuếch tán. Bằng cách định nghĩa lại tác vụ dưới dạng dịch chuyển miền ẩn có điều kiện thời gian, hệ thống truyền dẫn các latent của miền mục tiêu qua ranh giới phân đoạn và áp dụng cơ chế tự điều kiện hóa miền mục tiêu bị che (masked target-domain self-conditioning) trong quá trình huấn luyện.
- **Khuếch tán không gian ẩn cấu trúc:** Khung **Patch-PODiff-ViT** thay thế bộ tự mã hóa phi tuyến tính (nonlinear autoencoder) bằng phép phân tích Proper Orthogonal Decomposition (POD) phân đoạn cố định để định nghĩa không gian ẩn. Do bộ giải mã là tuyến tính và trực chuẩn, độ bất định của các hệ số ẩn có thể được lan truyền trực tiếp thành phương sai dự báo trong không gian vật lý mà không cần ước lượng Monte Carlo, giúp tiết kiệm bộ nhớ và tài nguyên tính toán trên các tác vụ siêu độ phân giải ảnh y tế và tự nhiên.
- **Thách thức trong đánh giá và tinh chỉnh 3DGS**:
  - Nghiên cứu về **3DGS** phát hiện ra rằng giao thức đánh giá kiểu MipNeRF360 truyền thống (giữ lại mỗi khung hình thứ N) thực chất chỉ đo lường khả năng nội suy (interpolation) do các khung hình lân cận đã được huấn luyện. Khi chuyển sang đánh giá khả năng ngoại suy (extrapolation) bằng giao thức "matched-count", hiệu suất giảm mạnh từ 3 đến 12dB.
  - **AnchorSplat** đề xuất cơ chế Point Anchor Mechanism hoạt động trực tiếp trên cấu trúc 3D gốc (source-free) để cải thiện chất lượng tài sản 3DGS bị nhiễu hoặc thiếu chi tiết. Phương pháp này thay thế việc tăng mật độ lặp đi lặp lại bằng cơ chế nhân một lần (single-pass multiplication), mang lại tốc độ vượt trội (nhanh hơn $10^5$ lần) và khả năng khái quát hóa zero-shot mạnh mẽ.
- **Tái tạo kiểu hình thực vật**: Quy trình đo đạc kiểu hình thực vật 3D vốn phức tạp và chậm chạp nay được tăng tốc vượt bậc nhờ **3DFM**. Khung làm việc mới thay thế bước khởi tạo COLMAP bằng phục hồi hình học feed-forward của 3DFM, kết hợp với 3DGS ràng buộc hình học và chuyển giao ngữ nghĩa 2D-sang-3D, cho phép tái tạo chính xác các cơ quan của cây từ video quay bằng smartphone chỉ trong chưa đầy 2 giây.

## 2. Thị giác máy tính nâng cao và Mô hình nền tảng
- **Thị giác máy tính nâng cao:** Nghiên cứu **SciFlow** giới thiệu phương pháp tự giám sát giúp cải thiện khả năng tổng quát hóa ước lượng dòng quang học (optical flow) từ miền tổng hợp sang miền thực tế bằng cách áp dụng nhiễu ngữ nghĩa chéo. Khung **SFDNet** đề xuất mô-đun phân tách phổ thích ứng (ASD) để phát hiện vật thể nhỏ bằng cách loại bỏ nhiễu nền ở các phổ tần số khác nhau. Cuối cùng, **PEC-CIR** giới thiệu kiến trúc Planner-Executor-Critic giúp cải thiện độ chính xác truy xuất hình ảnh tổng hợp bằng cách lập kế hoạch và tự đánh giá các câu truy vấn trước khi thực hiện tìm kiếm.
- **Thám hiểm không gian**: Nghiên cứu thực hiện chưng cất tri thức từ mô hình nền tảng hình học **MASt3R** (688M tham số) đã được fine-tune trên dữ liệu Mặt Trăng sang các mô hình học sinh gọn nhẹ hơn (giảm kích thước tới 7 lần) sử dụng khởi tạo dựa trên SVD cấu trúc. Mô hình học sinh này vẫn giữ được độ chính xác cao, phù hợp với tài nguyên tính toán hạn chế trên các tàu tự hành vũ trụ.
- **Cải thiện mô hình thị giác và phát hiện đối tượng**:
  - **LASER** giải quyết lỗi suy giảm chú ý thị giác ở các mô hình LVLM trong quá trình giải mã dài hạn. Bằng cách áp dụng phần thưởng Visual Grounding Reward và Sink Suppression Reward, LASER giúp mô hình duy trì sự tập trung vào các token thị giác quan trọng và ngăn chặn sự sụp đổ chú ý vào các vùng không có thông tin.
  - **G-CBM** đề xuất mô hình hộp đen khái niệm dựa trên đồ thị (Graph-based Concept Bottleneck Model), thực hiện khám phá khái niệm không giám sát qua NMF và biểu diễn chúng dưới dạng đồ thị khái niệm trên mỗi ảnh, giúp cải thiện độ chính xác phân loại ảnh y khoa và da liễu một cách trực quan, dễ giải thích.
  - **Hidden-Shot** giới thiệu cơ chế prompt ẩn giúp tăng cường khả năng thích ứng tác vụ one-shot của các mô hình thị giác tổng quát mức độ thấp (low-level vision generalist models) trên các tác vụ chưa từng được huấn luyện.
  - **CamoNAS** giới thiệu khung tìm kiếm kiến trúc thần kinh (NAS) nhận biết tần số để tối ưu hóa việc phát hiện đối tượng ngụy trang (COD).
  - **CPG-PAD** đề xuất khung chống giả mạo khuôn mặt (Presentation Attack Detection) bằng cách đưa các khái niệm trực quan liên quan đến cuộc tấn công vào không gian prompt của VLM.

## Nguồn (19)
- [[2026-07-04_radar_Spatial-Temporal_Expert_Learni|Spatial-Temporal Expert Learning for Video-based Person Re-identification]] · [link](https://arxiv.org/abs/2607.01353) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Mind_the_Gap_Standard_3DGS_Eva|Mind the Gap: Standard 3DGS Evaluation Primarily Measures Near-Trajectory Interpolation]] · [link](https://arxiv.org/abs/2607.01556) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_MIBE_Multi-subject_Interaction|MIBE: Multi-subject Interaction Benchmark and Evaluator for Personalized Image Generation]] · [link](https://arxiv.org/abs/2607.01383) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_CamoNAS_Neural_Architecture_Se|CamoNAS: Neural Architecture Search for Enhanced Camouflaged Object Detection]] · [link](https://arxiv.org/abs/2607.01870) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_The_Turning_Point_of_3D_Plant_|The Turning Point of 3D Plant Phenotyping: 3D Foundation Models Enable Minute-to-Second Cross-Crop Reconstruction and Beyond]] · [link](https://arxiv.org/abs/2607.01753) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_AnchorSplat_Fast_and_Structure|AnchorSplat: Fast and Structure Consistent Detail Synthesis for Gaussian Splatting]] · [link](https://arxiv.org/abs/2607.01290) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_CPG-PAD_Concept-Informed_Promp|CPG-PAD: Concept-Informed Prompts Guided Presentation Attack Detection]] · [link](https://arxiv.org/abs/2607.01303) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Beyond_Heatmaps_Unsupervised_C|Beyond Heatmaps: Unsupervised Concept-Graph Reasoning for Interpretable Visual Explanation]] · [link](https://arxiv.org/abs/2607.01416) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Hidden-Shot_Towards_One-Shot_T|Hidden-Shot: Towards One-Shot Task Generalization for Low-Level Vision Generalist Models]] · [link](https://arxiv.org/abs/2607.01535) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_LASER_A_Corrective_Lens_for_LV|LASER: A Corrective Lens for LVLMs via Visual Attention Preservation and Sink Suppression]] · [link](https://arxiv.org/abs/2607.01707) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-04_radar_Geometric_Foundation_Model_Dis|Geometric Foundation Model Distillation for Efficient Lunar 3D Reconstruction]] · [link](https://arxiv.org/abs/2607.01851) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_SciFlow_Semantic_Cross_Interfe|SciFlow: Semantic Cross Interference for Self-Supervised Optical Flow Domain Generalization]] · [link](https://arxiv.org/abs/2606.29004) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_HorizonRelight_Relighting_Long|HorizonRelight: Relighting Long-horizon Videos Consistently via Diffusion Transformers]] · [link](https://arxiv.org/abs/2606.29095) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Ground4D_Consistency-Aware_4D_|Ground4D: Consistency-Aware 4D Reconstruction from Monocular Video]] · [link](https://arxiv.org/abs/2606.28828) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_RefGlass-GS_A_UAV-Enabled_Fusi|RefGlass-GS: A UAV-Enabled Fusion Framework for Photorealistic, Semantic and Interactive Digitization of Reflective Glass Facades via Gaussian Splatting]] · [link](https://arxiv.org/abs/2606.28826) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Adaptive_Spectrum-Aware_Featur|Adaptive Spectrum-Aware Feature Disentangled Network for Small Object Detection]] · [link](https://arxiv.org/abs/2606.29029) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Patch-PODiff-ViT_Structured_La|Patch-PODiff-ViT: Structured Latent Diffusion with Patchwise POD for Super-Resolution and Uncertainty Quantification]] · [link](https://arxiv.org/abs/2606.31290) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_DLGStream_Dynamic_Language-emb|DLGStream: Dynamic Language-embedded Guassian Splatting for Open-vocabulary Enabled Free-viewpoint Video Streaming]] · [link](https://arxiv.org/abs/2606.28840) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
- [[2026-07-02_radar_Thinking_Before_Retrieving_Rob|Thinking Before Retrieving: Robust Zero-Shot Composed Image Retrieval via Strategic Planning and Self-Criticism]] · [link](https://arxiv.org/abs/2606.31222) · 📅 Wed, 01 Jul 2026 00:00:00 -0400
