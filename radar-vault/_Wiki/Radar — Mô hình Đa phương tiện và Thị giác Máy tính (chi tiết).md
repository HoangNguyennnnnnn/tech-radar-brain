---
source_count: 18
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-11'
---

# Mô hình Đa phương tiện và Thị giác Máy tính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Đa phương tiện và Thị giác Máy tính]] · 18 nguồn · 🗓 2026-07-03

## Tổng hợp đầy đủ

Các nghiên cứu mới trong lĩnh vực [[Thị giác Máy tính]] và [[Radar — Nghiên cứu AI- Thị giác Máy tính & Xử lý Đa phương thức|xử lý đa phương thức]] tập trung vào việc tối ưu hóa hiệu suất, độ chính xác và tính đa dạng dữ liệu:

- **Mô hình đếm đối tượng ABACUS [[2026-06-24_radar_ABACUS_Adapting_Unified_Founda|arXiv:2606.23835]]:** ABACUS xử lý đồng thời các tác vụ đếm đối tượng, đếm đám đông, đếm theo biểu thức tham chiếu và tạo ảnh tuân thủ số lượng. Mô hình tích hợp ba cải tiến: thu phóng thích ứng theo mật độ bằng bản đồ đối tượng; chính sách đếm ranh giới thông qua [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] để loại bỏ lỗi cắt biên; và chiến lược [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] nhất quán chu kỳ (cycle-consistent) giúp nhánh hiểu tự phê bình kết quả nhánh tạo. ABACUS đạt kết quả vượt trội trên 7 bộ dữ liệu chuẩn.

- **Tăng tốc [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM|MLLM]] với PriorTR [[2026-06-24_radar_Accelerating_Multimodal_Large_|arXiv:2606.24156]]:** Các phương pháp cắt giảm token thị giác trước đây thường dựa trên điểm chú ý (attention scores), nhưng điểm này dễ bị chi phối bởi định kiến vùng chú ý không liên quan đến hướng dẫn của mô hình. PriorTR tách biệt sự chú ý có điều kiện tác vụ khỏi định kiến này bằng cách đưa vào một "token rỗng" (null token) đóng vai trò như một đầu dò không phụ thuộc vào hướng dẫn trong khối chú ý, giúp tính toán cả hai thành phần trong một lượt truyền xuôi duy nhất mà không cần huấn luyện lại.

- **Định vị tài liệu chính xác với PreciseDoc [[2026-06-24_radar_An_LMM_for_Precisely_Grounding|arXiv:2606.24118]]:** Nhằm giải quyết việc định vị kém trong các tài liệu giàu văn bản, PreciseDoc được huấn luyện trên dữ liệu chất lượng cao chứa tọa độ chi tiết (bao gồm cả tài liệu viết tay giả lập có hiệu ứng camera). Mô hình áp dụng cơ chế [[Học tăng cường]] giám sát chung cả tác vụ định vị và lập luận để nâng cao chất lượng minh chứng.

- **Phát hiện xe vượt từ xe đạp [[2026-06-24_radar_A_Geometry-Informed_Computer_V|arXiv:2606.23699]]:** Hệ thống sử dụng một camera duy nhất gắn phía sau xe đạp, kết hợp mô hình phát hiện đối tượng RT-DETR và thuật toán theo dõi ByteTrack cùng mô-đun xác thực hình học ba giai đoạn. Thử nghiệm trên 315 sự kiện thực tế tại Ann Arbor, Michigan đạt tỷ lệ thu hồi 97,8% và không có báo động giả, nhận diện ý định vượt trước trung bình 2,44 giây.

- **Bộ dữ liệu Bengal-HP_RU [[2026-06-24_radar_Bengal-HP_RU_A_Dataset_of_Beng|arXiv:2606.24122]]:** Khắc phục sự thiếu hụt dữ liệu của người Nam Á trong các bộ dữ liệu tư thế đầu (vốn chủ yếu là người phương Tây hoặc Đông Á), bộ dữ liệu này cung cấp 12.894 ảnh chân dung người Bengal được [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] liên tục các góc yaw, pitch, roll, thu thập từ Wikimedia Commons và được hiệu chỉnh thủ công.

- **[[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|Đồng thiết kế]] cảm biến lái xe tự động [[2026-06-24_radar_Beyond_Bayer_Task-Optimal_Sens|arXiv:2606.24096]]:** Sử dụng một đường ống RAW-to-task khả vi, nghiên cứu chỉ ra rằng việc học trọng số mảng lọc màu (CFA) 2x2 là đòn bẩy thống trị giúp cải thiện mIoU thêm +0.017 (trên KITTI-360) và +0.023 (trên ACDC). Ngược lại, việc đồng thiết kế hàm truyền điểm sáng (optics PSF) lại mang lại kết quả tiêu cực do định luật bất đẳng thức xử lý dữ liệu.

- **Chuyển giao bộ mã hóa trong ASR luồng [[2026-06-24_radar_Data_Scale_Not_Latency_Shapes_|arXiv:2606.24169]]:** Thử nghiệm quét trên mô hình FastConformer 0,6 tỷ tham số ở 8 ngôn ngữ châu Âu cho thấy: lợi thế của việc khởi tạo bộ mã hóa [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] (ML) so với bộ mã hóa chỉ tiếng Anh (EN) sẽ giảm dần khi quy mô dữ liệu ngôn ngữ đích tăng lên (khoảng cách WER trung bình giảm từ +4,21% ở quy mô 100 giờ xuống còn +0.20% ở quy mô 2500 giờ), bất kể mức độ trễ của luồng truyền dữ liệu hay việc lượng hóa mô hình 4-bit.

- **Khử nhiễu moiré trên vải [[2026-06-24_radar_Fabric_Image_Demoireing_Benchm|arXiv:2606.24072]]:** Nhiễu moiré trên vải phức tạp hơn nhiễu trên màn hình do cấu trúc dệt bán tuần hoàn và dải tần rộng. Nghiên cứu giới thiệu khung tổng hợp vật lý và bộ dữ liệu chuẩn đầu tiên gồm 16.050 cặp ảnh vải đa độ phân giải có mức độ nhiễu kiểm soát được, đi kèm một mô hình cơ sở được tùy chỉnh cho tác vụ này.

- **Theo dõi đa động vật với HieDG:** Việc theo dõi nhiều động vật (MAT) gặp khó khăn do ngoại hình giống nhau và chuyển động bất thường. HieDG giải quyết bằng cách mã hóa các động lực hình học (vị trí, tỷ lệ, vận tốc) thành các mã rời rạc thông qua một sổ mã hai giai đoạn, giúp ổn định các trọng số chú ý liên khung hình và cải thiện các chỉ số HOTA, AssA, IDF1.

- **[[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|Khôi phục ảnh]] không cần dữ liệu huấn luyện (MG-SpaIR):** MG-SpaIR [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|khôi phục ảnh]] sạch từ một quan sát bị lỗi hỗn hợp (nhòe, nhiễu, mất điểm ảnh) bằng cách sử dụng biểu diễn thần kinh ẩn (INR) phân cấp thô-đến-mịn, kết hợp với điều hòa thưa miền ảnh để triệt tiêu các cấu trúc giả tần số cao.

- **Thích ứng VLM cho ảnh UAV (DroneFINE):** Các phương pháp [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số|PEFT]] thông thường thất bại trên ảnh UAV do tiền giả định thị giác của VLM tập trung vào tiền cảnh/cảnh tự nhiên, ngược lại với đặc điểm "nhìn từ trên cao, hậu cảnh chiếm ưu thế, vật thể nhỏ" của UAV. DroneFINE giải quyết bằng mô-đun HyperAdapter tự thích ứng cấu trúc và thuật toán SemanticGate sử dụng từ vựng hậu cảnh để chủ động triệt tiêu các phản hồi từ vùng không liên quan.

- **Tìm kiếm video thông minh với VideoSearch-R1:** Khung tác nhân này tương tác nhiều lượt với công cụ tìm kiếm video. Thay vì viết lại truy vấn dạng văn bản thô, VideoSearch-R1 sử dụng cơ chế Soft Query Refinement (SQR) để tinh chỉnh các token truy vấn trong không gian ẩn liên tục, được huấn luyện bằng thuật toán GRPO dựa trên phần thưởng của tác vụ hạ nguồn.

- **PixelEyes tách biệt suy luận và nhận thức:** Để tránh các quỹ đạo suy luận dài dòng và lặp lại do định vị sai mục tiêu, PixelEyes phân tách vai trò: bộ suy luận quyết định cần tìm gì, và một công cụ phân đoạn tham chiếu chuyên biệt (Mask-guided Visual Search) sẽ trả lời chính xác vị trí bằng mặt nạ (mask). Hệ thống sử dụng thuật toán tìm kiếm theo chiều rộng (BFS) trên các vùng ngữ nghĩa để loại bỏ các vòng lặp thừa.

- **Bộ theo dõi thích ứng SFDATrack nguồn:** Bộ theo dõi thích ứng tên miền không nguồn (source-free) giúp ước lượng trạng thái vật thể dưới điều kiện thời tiết bất lợi bằng cách sử dụng các khối Mamba tương tác kép (DIM) và chiếu nguyên mẫu siêu cầu (HPP).

- **Mô hình MSLA nhận diện chữ giáp cốt nguồn:** Mô hình Multi-Scale Layer Attention giúp nắm bắt các chi tiết tinh tế và biến thể hình học phức tạp của chữ giáp cốt (Oracle Bone Inscriptions).

- **Dự đoán chuyển động với Gated Affect Fusion nguồn:** Nghiên cứu ứng dụng biểu cảm khuôn mặt để dự đoán chuyển động của con người thông qua bộ biến đổi Gated Affect Transformer (GAT).

- **Định vị hành động với OnPoint nguồn:** Khung chưng cất đa cấp từ ngoại tuyến sang trực tuyến giúp định vị hành động theo thời gian trong video luồng (streaming) chỉ với một nhãn điểm thời gian cho mỗi thực thể.

- **Thích ứng mô hình khuếch tán với RetailSMV nguồn:** Nghiên cứu so sánh việc thích ứng mô hình khuếch tán video nền tảng (Cosmos3-Nano) bằng góc nhìn thứ nhất (egocentric) so với góc nhìn thứ ba (exocentric) trong môi trường bán lẻ, cho thấy góc nhìn thứ ba mang lại hiệu quả thích ứng vượt trội hoặc tương đương dù sử dụng ít dữ liệu hơn.

## Nguồn (18)
- [[2026-07-03_radar_HieDG_A_Hierarchical_Discrete_|HieDG: A Hierarchical Discrete Geometry-Guided Framework for Multi-Animal Tracking]] · [link](https://arxiv.org/abs/2607.00494) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_MG-SpaIR_Multi-grade_Sparse-gu|MG-SpaIR: Multi-grade Sparse-guided Implicit Representation for Training-Data-Free Image Restoration]] · [link](https://arxiv.org/abs/2607.00138) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_SFDATrack_Generalized_Source-F|SFDATrack: Generalized Source-Free Domain Adaptive Tracking Under Adverse Weather Conditions]] · [link](https://arxiv.org/abs/2607.00369) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Enhancing_Oracle_Bone_Inscript|Enhancing Oracle Bone Inscription Recognition via Multi-Scale Layer Attention]] · [link](https://arxiv.org/abs/2607.00057) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_DroneFINE_Domain-Aware_Paramet|DroneFINE: Domain-Aware Parameter-Efficient Fine-Tuning of Vision-Language Detectors for Drone Images]] · [link](https://arxiv.org/abs/2607.00338) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_VideoSearch-R1_Iterative_Video|VideoSearch-R1: Iterative Video Retrieval and Reasoning via Soft Query Refinement]] · [link](https://arxiv.org/abs/2607.00446) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_PixelEyes_Decoupling_Perceptio|PixelEyes: Decoupling Perception and Reasoning for Pinpoint Visual Evidence Seeking]] · [link](https://arxiv.org/abs/2607.00115) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_Learning_When_to_Listen_Gated_|Learning When to Listen: Gated Affect Fusion for Human Motion Prediction]] · [link](https://arxiv.org/abs/2607.00296) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_OnPoint_Offline-to-Online_Mult|OnPoint: Offline-to-Online Multi-Level Distillation for Point-Supervised Online Temporal Action Localization]] · [link](https://arxiv.org/abs/2607.00289) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-07-03_radar_RetailSMV_Exocentric_vs_Egocen|RetailSMV: Exocentric vs. Egocentric Adaptation of Foundation Video World Models in Retail]] · [link](https://arxiv.org/abs/2607.00310) · 📅 Thu, 02 Jul 2026 00:00:00 -0400
- [[2026-06-24_radar_ABACUS_Adapting_Unified_Founda|ABACUS: Adapting Unified Foundation Model for Bridging Image Count Understanding and Generation]] · [link](https://arxiv.org/abs/2606.23835) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Accelerating_Multimodal_Large_|Accelerating Multimodal Large Language Models with Prior-Corrected Token Reduction]] · [link](https://arxiv.org/abs/2606.24156) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_An_LMM_for_Precisely_Grounding|An LMM for Precisely Grounding Elements in Documents]] · [link](https://arxiv.org/abs/2606.24118) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_A_Geometry-Informed_Computer_V|A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle]] · [link](https://arxiv.org/abs/2606.23699) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Bengal-HP_RU_A_Dataset_of_Beng|Bengal-HP_RU: A Dataset of Bengal People For Head Pose Estimation]] · [link](https://arxiv.org/abs/2606.24122) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Beyond_Bayer_Task-Optimal_Sens|Beyond Bayer: Task-Optimal Sensor Co-Design for Robust Autonomous-Driving Segmentation]] · [link](https://arxiv.org/abs/2606.24096) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Data_Scale_Not_Latency_Shapes_|Data Scale, Not Latency, Shapes Cross-Lingual Encoder Transfer in Streaming ASR]] · [link](https://arxiv.org/abs/2606.24169) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-24_radar_Fabric_Image_Demoireing_Benchm|Fabric Image Demoir\'eing Benchmark from Synthesis to Restoration]] · [link](https://arxiv.org/abs/2606.24072) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Thiết kế thương hiệu và định hướng hình ảnh]]
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình]]