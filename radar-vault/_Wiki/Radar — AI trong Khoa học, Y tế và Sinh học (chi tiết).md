---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-21'
---

# AI trong Khoa học, Y tế và Sinh học — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong Khoa học, Y tế và Sinh học]] · 6 nguồn · 🗓 2026-07-19

## Tổng hợp đầy đủ

- **[[Radar — AI trong Khoa học, Y tế và Sinh học|scVision]] trong sinh học đơn bào**: Thay vì biểu diễn tế bào dưới dạng chuỗi gene token (bỏ qua mối quan hệ và mức độ biểu hiện của gene), scVision sử dụng vận chuyển tối ưu (optimal transport) để đặt các gene tại các vị trí cố định trên một sơ đồ chung. Transcriptome được chuyển thành hình ảnh liên tục nơi các chương trình gene xuất hiện dưới dạng kết cấu cục bộ. Mô hình ViT được huấn luyện trên 72 triệu tế bào người đạt độ chính xác cao nhất trong phân loại loại tế bào zero-shot mà không cần tinh chỉnh.
- **[[Radar — AI trong Khoa học, Y tế và Sinh học|BrainPilot]] tăng tốc nghiên cứu não bộ**: Hệ thống giải quyết các vấn đề của [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] thông thường như thiếu chuyên môn, bịa đặt thông tin và mất phương hướng suy luận. BrainPilot sử dụng một tác nhân PI điều phối các tác nhân chuyên gia, dựa trên cơ sở tri thức gồm 7,233 mục và thư viện 72 phương pháp luận. Mọi bước đi được ghi lại trong Graph of Trace để nhà nghiên cứu kiểm tra, kết hợp tác nhân Auditor để phát hiện thông tin bịa đặt.
- **Giảm thiểu thiên vị bằng dữ liệu tổng hợp**: Trong phân loại ảnh chụp CT ngực COVID-19, việc sử dụng tập dữ liệu tổng hợp cân bằng nhân khẩu học làm tiền huấn luyện (pretraining prior) mang lại hiệu quả dữ liệu thực tế gấp 100 lần so với việc tăng cường dữ liệu chung (joint augmentation). Trong đánh giá (evaluation), tập dữ liệu tổng hợp giúp tái tạo chính xác thứ hạng phân nhóm của một oracle thực tế, giải quyết vấn đề thiếu mẫu của các nhóm thiểu số trong các cuộc kiểm toán công bằng.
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
- [[2026-07-18_radar_Can_Tokens_Compete_Token_Repre|Can Tokens Compete? Token Representations against Supervised CNN Backbones for BirdCLEF+ 2026]] · [link](https://arxiv.org/abs/2607.14474) · 📅 Sat, 18 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)]]
- [[Radar — AI trong Khoa học, Y tế và Đời sống]]