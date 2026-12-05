---
aliases: []
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-20
---

# AI trong Khoa học, Y tế và Đời sống — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Khoa học, Y tế và Đời sống]] · 8 nguồn · 🗓 2026-07-20

## Tổng hợp đầy đủ

- **[[Radar — AI trong Khoa học, Y tế và Đời sống|scVision]] - Mô hình nền tảng thị giác cho sinh học tế bào**: Khác với các mô hình ngôn ngữ tế bào đơn truyền thống coi mỗi tế bào là một chuỗi các token gen, [[Radar — AI trong Khoa học, Y tế và Đời sống|scVision]] sử dụng thuật toán vận chuyển tối ưu (optimal transport) để sắp xếp các gen vào các vị trí cố định trên một bố cục chung. Phương pháp này biến transcriptome thành một hình ảnh liên tục, nơi các chương trình gen xuất hiện dưới dạng kết cấu cục bộ. Được huấn luyện trên 72 triệu tế bào người, scVision đạt độ chính xác cao nhất trong việc chú thích loại tế bào mà không cần tinh chỉnh.
- **Giảm thiểu định kiến trong y tế bằng hình ảnh tổng hợp**: Nghiên cứu sử dụng mô hình Stable Diffusion 2.1 được tinh chỉnh để tạo ra các hình ảnh CT ngực COVID-19 có điều kiện nhân khẩu học. Kết quả cho thấy việc sử dụng dữ liệu tổng hợp cân bằng để tiền huấn luyện (pretraining prior) hiệu quả hơn gấp 100 lần so với việc tăng cường dữ liệu đồng thời (joint augmentation). Đồng thời, tập dữ liệu tổng hợp này cũng giúp phát hiện chính xác các định kiến chủng tộc trong các bộ phân loại bệnh khi tập dữ liệu thực tế bị thiếu mẫu của các nhóm thiểu số.
- **Tối ưu hóa mô hình vật lý và hệ động lực**:
  - **DynaBase**: Các nhà nghiên cứu đã rút gọn mô hình DynaMix thành DynaBase - một mô hình tối giản chỉ có 2 tham số. DynaBase dự báo bằng cách kết hợp tuyến tính trạng thái ẩn hiện tại với các điểm lân cận trong ngữ cảnh. Dù cực kỳ đơn giản, DynaBase vẫn đạt hiệu suất tái cấu trúc zero-shot cạnh tranh trên các hệ thống hỗn loạn (chaotic) và tuần hoàn.
  - **RTS Smoother-Guided Learning**: Đề xuất khung vật lý-nơ-ron lai sử dụng bộ lọc làm mượt Rauch-Tung-Striebel (RTS) để ước tính các trạng thái ẩn từ các phép đo không đầy đủ, giúp học các thành phần phương trình vi phân thường (ODE) chưa biết trong các hệ thống động lực học phức tạp.
  - **LLPR (Last-Layer-Projection Regression)**: Giải pháp ước tính độ không chắc chắn giá rẻ cho các mô hình trường lực học máy (MLFF). LLPR giúp xác định các tập dữ liệu huấn luyện nhỏ gọn nhưng có giá trị cao, giúp đạt độ chính xác tối đa trong khi giảm thiểu đáng kể số lượng nhãn cấu trúc điện tử cần thiết.
- **Phát hiện âm thanh sinh học (BirdCLEF+ 2026)**: Đội ngũ DS@GT ARC đã xây dựng một hệ thống giám sát âm thanh đa nhãn cho các loài động vật tại vùng ngập nước Pantanal. Hệ thống kết hợp mô hình nền tảng Perch v2 đóng băng, mạng phát hiện sự kiện âm thanh HGNetV2-B0 được huấn luyện và một đầu nguyên mẫu phi điểu (non-bird prototypical head), đạt điểm số 0.936 trên bảng xếp hạng tư nhân (hạng 1894) trong giới hạn tính toán 90 phút của CPU.
- **Đa dạng hóa hình ảnh tạo sinh**: Đề xuất mục tiêu [[Học tăng cường]] nhóm "multi-axis max@K" giúp cải thiện độ bao phủ của các chế độ hình ảnh được chỉ định về mặt ngữ nghĩa, tăng điểm số công bằng (Fairness Score) từ 0.23 đến 0.36 trên mô hình SD3.5-M mà vẫn giữ nguyên chất lượng hình ảnh và căn chỉnh văn bản.

---

## Nguồn (8)
- [[2026-07-18_radar_BrainPilot_Automating_Brain_Di|BrainPilot: Automating Brain Discovery with Agentic Research]] · [link](https://arxiv.org/abs/2607.15079) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Demographically-Conditioned_Sy|Demographically-Conditioned Synthetic Medical Images for Bias Mitigation and Bias Detection in Disease Classifiers]] · [link](https://arxiv.org/abs/2607.14984) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_A_Minimal_Interpretable_Archit|A Minimal Interpretable Architecture for Zero-Shot Reconstruction of Dynamical Systems]] · [link](https://arxiv.org/abs/2607.14937) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_RTS_Smoother-Guided_Learning_o|RTS Smoother-Guided Learning of Physics-Based Neural Differential Models]] · [link](https://arxiv.org/abs/2607.15180) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Multi-Axis_MaxK_Reinforcement_|Multi-Axis Max@K Reinforcement Learning for Representative Diversity in Text-to-Image Generation]] · [link](https://arxiv.org/abs/2607.14962) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_A_vision_foundation_model_for_|A vision foundation model for single-cell biology via spatial gene cartography]] · [link](https://arxiv.org/abs/2607.14163) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Full-data_accuracy_with_fewer_|Full-data accuracy with fewer labels for training and fine-tuning machine-learning force fields]] · [link](https://arxiv.org/abs/2607.14486) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Can_Tokens_Compete_Token_Repre|Can Tokens Compete? Token Representations against Supervised CNN Backbones for BirdCLEF+ 2026]] · [link](https://arxiv.org/abs/2607.14474) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400

---

> 🔗 Gộp từ chủ đề gần-trùng «Radar — AI trong Khoa học, Y tế và Sinh học» (dedupe  (chi tiết))

# AI trong Khoa học, Y tế và Sinh học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Khoa học, Y tế và Đời sống]] · 6 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **[[Radar — AI trong Khoa học, Y tế và Đời sống|scVision]] trong sinh học đơn bào**: Thay vì biểu diễn tế bào dưới dạng chuỗi gene token (bỏ qua mối quan hệ và mức độ biểu hiện của gene), scVision sử dụng vận chuyển tối ưu (optimal transport) để đặt các gene tại các vị trí cố định trên một sơ đồ chung. Transcriptome được chuyển thành hình ảnh liên tục nơi các chương trình gene xuất hiện dưới dạng kết cấu cục bộ. Mô hình ViT được huấn luyện trên 72 triệu tế bào người đạt độ chính xác cao nhất trong phân loại loại tế bào zero-shot mà không cần tinh chỉnh.
- **[[Radar — AI trong Khoa học, Y tế và Đời sống|BrainPilot]] tăng tốc nghiên cứu não bộ**: Hệ thống giải quyết các vấn đề của [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] thông thường như thiếu chuyên môn, bịa đặt thông tin và mất phương hướng suy luận. BrainPilot sử dụng một tác nhân PI điều phối các tác nhân chuyên gia, dựa trên cơ sở tri thức gồm 7,233 mục và thư viện 72 phương pháp luận. Mọi bước đi được ghi lại trong Graph of Trace để nhà nghiên cứu kiểm tra, kết hợp tác nhân Auditor để phát hiện thông tin bịa đặt.
- **Giảm thiểu thiên vị bằng [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]]**: Trong phân loại ảnh [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|chụp CT]] ngực COVID-19, việc sử dụng tập [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] cân bằng nhân khẩu học làm tiền huấn luyện (pretraining prior) mang lại hiệu quả dữ liệu thực tế gấp 100 lần so với việc tăng cường dữ liệu chung (joint augmentation). Trong đánh giá (evaluation), tập dữ liệu tổng hợp giúp tái tạo chính xác thứ hạng phân nhóm của một oracle thực tế, giải quyết vấn đề thiếu mẫu của các nhóm thiểu số trong các cuộc kiểm toán công bằng.
- **Các nghiên cứu khoa học khác**:
  - *LLPR (last-layer-projection regression)*: Công cụ ước lượng độ bất định chi phí thấp cho các cấu hình phân tử. LLPR giúp xác định các tập huấn luyện nhỏ nhưng giá trị cao cho MLFFs, tự động phát hiện các cấu trúc phối trí không vật lý trước khi dán nhãn DFT.
  - *RTS Smoother-Guided Learning*: Khung kết hợp neural-physics giúp học các thành phần động học chưa biết trong hệ phương trình vi phân từ các phép đo không đầy đủ, cải thiện khả năng tái tạo trạng thái ẩn và dự đoán dài hạn.
  - *BirdCLEF+ 2026*: Đội DS@GT ARC xây dựng mô hình phát hiện đa nhãn tiếng kêu động vật tại đầm lầy Pantanal, so sánh hiệu suất giữa mô hình CNN giám sát truyền thống (Perch v2, HGNetV2-B0) và các biểu diễn dựa trên token (neural audio codecs vs semantic embeddings).

---

## Nguồn (6)
- [[2026-07-18_radar_BrainPilot_Automating_Brain_Di|BrainPilot: Automating Brain Discovery with Agentic Research]] · [link](https://arxiv.org/abs/2607.15079) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Demographically-Conditioned_Sy|Demographically-Conditioned Synthetic Medical Images for Bias Mitigation and Bias Detection in Disease Classifiers]] · [link](https://arxiv.org/abs/2607.14984) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_RTS_Smoother-Guided_Learning_o|RTS Smoother-Guided Learning of Physics-Based Neural Differential Models]] · [link](https://arxiv.org/abs/2607.15180) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_A_vision_foundation_model_for_|A vision foundation model for single-cell biology via spatial gene cartography]] · [link](https://arxiv.org/abs/2607.14163) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Full-data_accuracy_with_fewer_|Full-data accuracy with fewer labels for training and fine-tuning machine-learning force fields]] · [link](https://arxiv.org/abs/2607.14486) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Can_Tokens_Compete_Token_Repre|Can Tokens Compete? Token Representations against Supervised CNN Backbones for BirdCLEF+ 2026]] · [link](https://arxiv.org/abs/2607.14474) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)]]
- [[Radar — AI trong Khoa học, Y tế và Đời sống]]