---
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-11'
---

# Nghiên cứu Thuật toán, Biểu diễn Tri thức & Ứng dụng Kỹ thuật (Algorithms, Knowl — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu Thuật toán, Biểu diễn Tri thức & Ứng dụng Kỹ thuật (Algorithms, Knowl]] · 15 nguồn · 🗓 2026-06-30

## Tổng hợp đầy đủ

- **Cơ chế chạy nhân CUDA (Bài 15)**: Bài viết kỹ thuật chuyên sâu giải thích chi tiết những gì xảy ra ở cấp độ phần cứng và phần mềm khi chạy một chương trình CUDA đơn giản (cộng hai vectơ) trên card đồ họa RTX 4090, từ hàng chục triệu chỉ thị CPU, các tệp thiết bị, 900 lệnh ioctl cho đến thanh ghi doorbell ánh xạ bộ nhớ.
- **Phân tích trực quan đồng hồ đeo tay (Bài 19)**: Đề xuất một mô hình nhúng và hệ thống phân tích trực quan tương tác để khám phá các bộ sưu tập đồng hồ đeo tay lớn dựa trên các thuộc tính hình ảnh và ngữ nghĩa không đồng nhất, kết hợp phân đoạn mặt số bằng U-Net, dự đoán loại đồng hồ bằng Vision Transformer và biểu diễn màu sắc qua bảng màu CIELAB.
- **COOPA cho Nghiên cứu Vận hành (Bài 22)**: Giới thiệu COOPA (COoperative OPerations Agent), kiến trúc đại lý LLM mô-đun giúp giải quyết các bài toán Nghiên cứu Vận hành (OR). Hệ thống kết hợp mô hình hóa dựa trên độ tin cậy lặp đi lặp lại, giải thích nguồn gốc ở cấp độ phần tử và định tuyến đa trình giải (multi-solver routing) đến các đại lý tối ưu hóa chuyên biệt, giúp cải thiện độ chính xác vượt trội so với các phương pháp cơ sở.
- **GNBAN dự báo nhu cầu bán lẻ (Bài 23)**: Đề xuất Graph Neural Basis Attention Network (GNBAN) để dự báo nhu cầu dài hạn trong hệ thống phân cấp bán lẻ quy mô lớn (hàng chục nghìn sản phẩm, cửa hàng). Mô hình biểu diễn dữ liệu dưới dạng đồ thị không đồng nhất và phân rã dự báo thành các thành phần xu hướng, mùa vụ và tổng quát thông qua cơ chế chú ý theo từng cơ sở (per-basis attention).
- **SemCityLoc định vị trên không (Bài 26)**: Đề xuất SemCityLoc, hệ thống căn chỉnh hình học-ngữ nghĩa giúp ước lượng tư thế 6DoF của UAV bằng cách khớp các bề mặt ngữ nghĩa và độ sâu đơn mắt từ mô hình nền tảng với các mô hình thành phố 3D chuẩn hóa (LoD), cải thiện đáng kể độ chính xác trong các khu vực đô thị phức tạp.
- **TeRoR nhúng đồ thị tri thức thời gian (Bài 30)**: Đề xuất phương pháp TeRoR giúp cải thiện biểu diễn thực thể và quan hệ trong Đồ thị Tri thức Thời gian (TKGs) bằng cách chia nhỏ sự tiến hóa thời gian của các nhúng thực thể và thực hiện các phép biến đổi quay độc lập trên các thực thể đầu và cuối trong không gian vectơ phức.
- **vMFProto phân loại có thể giải thích (Bài 31)**: Đề xuất vMFProto, một khung nguyên mẫu bộ phận phân phối mô hình hóa mỗi lớp dưới dạng hỗn hợp các thành phần von Mises-Fisher trên hình cầu, sử dụng [[Radar — Ứng dụng AI và tự động hóa trong công nghiệp, vận tải và tài chính|vận tải]] tối ưu entropy (OT) để gán các mảnh ảnh vào nguyên mẫu, giúp tăng tính giải thích và độ bền bỉ cho mô hình phân loại.
- **Odyssey bảo toàn sự thật cục bộ (Bài 32)**: Giới thiệu khung phạm trù Odyssey để xây dựng các mô hình nền tảng bảo toàn sự thật cục bộ và có thể kiểm chứng được dưới dạng các cấu trúc liên kết của các xưởng đúc tri thức (foundries).
- **Khử nhiễu ảnh ICF tự giám sát (Bài 33)**: Nghiên cứu triển khai khung tự giám sát Log-Domain Noisier2Inverse để khử nhiễu ảnh phản ứng nhiệt hạch kiểm soát (ICF) bị lỗi nhiễu đều nhân tính (Multiplicative Uniform noise), đạt mức cải thiện PSNR lên tới +19.46dB so với ảnh gốc bị nhiễu mà không cần dữ liệu sạch làm mẫu đối chứng khi huấn luyện.
- **SpatialUAV đánh giá trí tuệ không gian (Bài 35)**: Giới thiệu SpatialUAV, bộ benchmark đánh giá trí tuệ không gian cho UAV tầm thấp gồm 4.331 trường hợp thuộc 14 loại tác vụ chi tiết (nhận thức, cộng tác không-không, không-đất và hiểu chuyển động), chỉ ra các mô hình ngôn ngữ-thị giác hiện tại vẫn còn khoảng cách rất lớn so với con người.
- **HybridCodec cho mô hình ngôn ngữ giọng nói (Bài 36)**: Đề xuất HybridCodec kết hợp các biểu diễn rời rạc được nén theo thời gian với các phần dư liên tục được giảm chiều không gian, giúp cải thiện đáng kể khả năng giữ nguyên đặc trưng của người nói trong các mô hình ngôn ngữ giọng nói so với các phương pháp chỉ dùng biểu diễn rời rạc.
- **LaViD [[Radar — Kỹ thuật Huấn luyện, Chưng cất và Tối ưu hóa Mô hình Lớn|chưng cất]] tri thức đa phương thức (Bài 38)**: Giới thiệu Language-to-Visual Knowledge Distillation (LaViD), khung chuyển giao tri thức khái niệm cấp cao từ một mô hình giáo viên chỉ có ngôn ngữ (LLM) sang mô hình học sinh chỉ có thị giác bằng cách yêu cầu LLM tạo ra các câu hỏi trắc nghiệm (MCQs) thăm dò sự khác biệt ngữ nghĩa giữa các lớp hình ảnh.
- **Tổng hợp thiết kế tự động AiD (Bài 48)**: Đề xuất phương pháp tổng hợp thiết kế tính toán (CDS) ứng dụng học sâu và [[Radar — Tiến bộ trong Mô hình ngôn ngữ lớn (LLM) và AI tạo sinh|AI tạo sinh]] để tự động hóa việc tạo ra các hệ thống công nghệ cao mới (như hệ thống truyền động điện và định kích thước không gian) với sự giám sát tối thiểu của con người.
- **OperatorSHAP cho toán tử thần kinh (Bài 55)**: Giới thiệu OperatorSHAP, phương pháp ước lượng giá trị Shapley không phụ thuộc vào lưới tọa độ dành cho các toán tử thần kinh (neural operators) trong các ứng dụng vật lý, cho phép giải thích nhất quán trên các độ phân giải và kích thước lưới khác nhau mà không cần huấn luyện lại.
- **Tính điểm RANSAC cải tiến (Bài 60)**: Đề xuất phương pháp tính điểm RANSAC mới bằng cách tích phân giải tích quy mô điểm nội biên (inlier scale) dưới dạng đóng với phân phối tiên nghiệm Inverse-Gamma nghịch đảo, loại bỏ hoàn toàn tham số quy mô do người dùng thiết lập và giúp thuật toán tự thích ứng tốt trên cả vùng dữ liệu giàu và nghèo.

---

## Nguồn (15)
- [[2026-06-30_radar_What_happens_when_you_run_a_CU|What happens when you run a CUDA kernel?]] · [link](https://fergusfinn.com/blog/what-happens-when-you-run-a-gpu-kernel/) · 📅 Mon, 29 Jun 2026 13:11:08 +0000
- [[2026-06-30_radar_A_Multi-Attribute_Latent_Space|A Multi-Attribute Latent Space for Visual Analysis of Watches]] · [link](https://arxiv.org/abs/2606.27897) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_COOPA_A_Modular_LLM_Agent_Arch|COOPA: A Modular LLM Agent Architecture for Operations Research Problems]] · [link](https://arxiv.org/abs/2606.27611) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_GNBAN_Graph_Neural_Basis_Atten|GNBAN: Graph Neural Basis Attention Networks for Long-Horizon Forecasting over Large Entity Sets]] · [link](https://arxiv.org/abs/2606.27863) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_SemCityLoc_Aerial_6DoF_Localiz|SemCityLoc: Aerial 6DoF Localization Using Semantic 3D City Models]] · [link](https://arxiv.org/abs/2606.27444) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_TeRoR_Decoupled_Temporal_Rotat|TeRoR: Decoupled Temporal Rotation with Relational Circular Region for Temporal Knowledge Graph Embedding]] · [link](https://arxiv.org/abs/2606.27651) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Beyond_Points_Spherical_Distri|Beyond Points: Spherical Distributional Part Prototypes for Interpretable Classification]] · [link](https://arxiv.org/abs/2606.27582) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Odyssey_Constructing_Verifiabl|Odyssey: Constructing Verifiable Local Truth-Preserving Foundation Models]] · [link](https://arxiv.org/abs/2606.27593) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Denoising_ICF_Images_with_Mult|Denoising ICF Images with Multiplicative Uniform Noise: A Self-Supervised Study Based on the Log-Domain Noisier2Inverse Framework]] · [link](https://arxiv.org/abs/2606.27635) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_SpatialUAV_Benchmarking_Spatia|SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion]] · [link](https://arxiv.org/abs/2606.27876) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_HybridCodec_Modeling_Discrete_|HybridCodec: Modeling Discrete and Continuous Representations for Efficient Speech Language Models]] · [link](https://arxiv.org/abs/2606.27627) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_Large_Language_Model_Teaches_V|Large Language Model Teaches Visual Students: Cross-Modality Transfer of Fine-Grained Conceptual Knowledge]] · [link](https://arxiv.org/abs/2606.27527) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_AI-Driven_Synthesis_for_High-T|AI-Driven Synthesis for High-Tech System Design: Automating Innovation]] · [link](https://arxiv.org/abs/2606.28126) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_OperatorSHAP_Fast_and_Accurate|OperatorSHAP: Fast and Accurate Shapley Value Estimation for Neural Operators]] · [link](https://arxiv.org/abs/2606.28065) · 📅 Mon, 29 Jun 2026 00:00:00 -0400
- [[2026-06-30_radar_RANSAC_Scoring_Done_Right|RANSAC Scoring Done Right]] · [link](https://arxiv.org/abs/2606.27385) · 📅 Mon, 29 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Hệ điều hành, Lập trình & Công cụ phát triển phần mềm]]
- [[Radar — Nghiên cứu và Phát triển AI (Kỹ thuật)]]
- [[Radar — Xử lý Ngôn ngữ Tự nhiên và Biểu diễn Tri thức]]
- [[Radar — Nghiên cứu học thuật & Thuật toán AI tiên tiến]]
- [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn]]